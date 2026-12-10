#!/usr/bin/env python3
"""eglog's GPU-time placement (4 Dec 2026). Run: python3 tests/test_gpu_align.py (exit 0 = pass). Standard library.

The fault it guards: EDEN_GPU_TIME lines keep coming (own ~5 s clock) through a load with no presents. Counting them
back from the session's end shifted every line before the load. A synthetic alpha-style run: a 60 fps menu, a 20 s
load with one long frame block and one eden line (as real loads log) while GPU lines keep coming every 5 s, a 20 fps field stretch at 30 ms of GPU a frame, a second load, then a 14 fps
stretch at 42 ms a frame. The field stretch must read about 30 ms a frame and the later one about 42.
"""
import gzip, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import eglog  # noqa: E402


def vi(t, frames):
    fps = frames / 5.0
    return (f"[{t:12.6f}] Service <Info> core/hle/service/nx2_gsv.h:2171:PresentClientBuffer: nx2:vi2 5 s: {frames} frames, "
            f"{fps:.1f} fps, mean {1000 / fps:.1f} ms, 1% low {1000 / fps:.1f} ms, worst {1000 / fps:.1f} ms, fence 1.0 ms\n")


def make(folder, start=12.0):
    # (seconds, fps, gpu ms a frame); fps 0 = a load: no presents, so no eden line and no frame block
    plan = [(30, 60, 0.4), (20, 0, 0), (40, 20, 30.0), (15, 0, 0), (60, 14, 42.0)]
    eden, heap, t, gpu_t, ft = [], [], start, start + 2.3, start   # the GPU clock runs 2.3 s off the frame blocks
    events = []
    for secs, fps, gms in plan:
        if not fps:   # a load: one present at its end, so ONE eden line and ONE long frame block (seconds=secs),
            eden.append((t + secs, vi(t + secs, 1)))           # while the GPU keeps a line every 5 s (the real fault)
            events.append((t + secs, f"EDEN_VULKAN_FRAME frames=1 seconds={secs:.6f} fps={1 / secs:.3f} worst_ms=1 total=1 not_shown=0 clock_hz=60.0\n"))
        for k in range(secs // 5 if fps else 0):
            t0 = t + 5 * k
            eden.append((t0 + 5, vi(t0 + 5, fps * 5)))
            events.append((t0 + 5, f"EDEN_VULKAN_FRAME frames={fps * 5} seconds=5.000000 fps={fps:.3f} worst_ms=1 total=1 not_shown=0 clock_hz=60.0\n"))
        t += secs
    # GPU lines every 5 s of their own clock, through the loads
    g = gpu_t
    while g + 5 <= t:
        mid = g + 2.5
        seg_t, busy = start, 0.0
        for secs, fps, gms in plan:
            if seg_t <= mid < seg_t + secs: busy = fps * 5 * gms if fps else 900.0   # loads: GPU busy, no frames
            seg_t += secs
        events.append((g + 5, f"EDEN_GPU_TIME wall_ms=5000.0 busy_ms={busy:.1f} submissions=100 max_ms=1.00 cumulative_ns=1 cumulative_submissions=1 pending=1\n"))
        g += 5
    # heap.log's frame blocks start at the first present; the GPU clock starts 2.3 s later: both are "running" clocks
    events.sort()
    os.makedirs(folder, exist_ok=True)
    with gzip.open(os.path.join(folder, "eden_log.txt.gz"), "wt") as f:
        f.writelines(l for _, l in eden)
    with open(os.path.join(folder, "heap.log"), "w") as f:
        f.writelines(l for _, l in events)
    open(os.path.join(folder, "env.txt"), "w").write("EDEN_GPU_TIME=1\n")


def main():
    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "runs", "Tester", "2026-12-04-GA1")
        make(folder)
        r = eglog.load(folder)
        field = [w.gpu_ms_per_frame for w in r.windows if abs(w.fps - 20) < 0.1 and w.gpu_ms_per_frame is not None]
        late = [w.gpu_ms_per_frame for w in r.windows if abs(w.fps - 14) < 0.1 and w.gpu_ms_per_frame is not None]
        # interior windows only: a window at a stretch's edge can share a GPU line with the load beside it
        field_in, late_in = field[1:-1], late[1:-1]
        checks = [
            ("placed by the heap fit", (getattr(r, "gpu_align", None) or "").startswith("heap fit")),
            ("field stretch has GPU time", len(field_in) >= 4),
            ("field stretch reads ~30 ms a frame", all(abs(x - 30.0) < 1.0 for x in field_in)),
            ("later stretch reads ~42 ms a frame", all(abs(x - 42.0) < 1.0 for x in late_in)),
            # review of #65: the fit must land on the true offset (the GPU clock starts 14.3 s into eden's clock), not
            # one window early, and a window at a stretch's edge must get its own GPU time, not the next window's
            ("offset within 1 s of the truth (14.3)", r.gpu_offset is not None and abs(r.gpu_offset - 14.3) < 1.0),
            ("the walk's last window reads ~30, not the load's", abs(field[-1] - 30.0) < 6.0),
        ]
        # review of #65: a truncated last GPU line, or one with text in front of it, must not crash load() or shift
        # the other lines
        with open(os.path.join(folder, "heap.log"), "a") as f:
            f.write("xx EDEN_GPU_TIME wall_ms=5000.0 busy_ms=1.0 submissions=1 max_ms=1.00 cumulative_ns=1\n")
            f.write("EDEN_GPU_TIME wall_ms=5000.0 busy_ms=12")
        r2 = eglog.load(folder)
        checks.append(("a truncated or prefixed GPU line is skipped", len(r2.gpu) == len(r.gpu) and r2.gpu_offset == r.gpu_offset))
        # review of #65: stderr-only lines with nothing to fit stay end-aligned (shift 0), not at -7.5 s
        sfold = os.path.join(d, "runs", "Tester", "2026-12-04-GA2"); os.makedirs(sfold)
        with gzip.open(os.path.join(sfold, "eden_log.txt.gz"), "wt") as f:
            f.writelines(vi(12.0 + 5 * k, 100) for k in range(1, 9))
        with open(os.path.join(sfold, "stderr.log"), "w") as f:
            f.writelines("EDEN_GPU_TIME wall_ms=5000.0 busy_ms=2000.0 submissions=10 max_ms=1.00\n" for _ in range(8))
        r3 = eglog.load(sfold)
        checks.append(("stderr with nothing to fit stays end-aligned", "no fit" in (r3.gpu_align or "") and abs(r3.gpu_offset - (r3.windows[-1].t - 40.0)) < 0.01))
        # review of #65 (approval nits): a heap.log run with under 6 frame blocks is labelled as such, not "stderr"
        hfold = os.path.join(d, "runs", "Tester", "2026-12-04-GA3"); os.makedirs(hfold)
        with gzip.open(os.path.join(hfold, "eden_log.txt.gz"), "wt") as f:
            f.writelines(vi(12.0 + 5 * k, 100) for k in range(1, 9))
        with open(os.path.join(hfold, "heap.log"), "w") as f:
            for k in range(3):
                f.write("EDEN_VULKAN_FRAME frames=100 seconds=5.000000 fps=20.000 worst_ms=1 total=1 not_shown=0 clock_hz=60.0\n")
                f.write("EDEN_GPU_TIME wall_ms=5000.0 busy_ms=2000.0 submissions=10 max_ms=1.00 cumulative_ns=1\n")
        r4 = eglog.load(hfold)
        checks.append(("heap.log with under 6 blocks says so", (r4.gpu_align or "").startswith("heap.log (under 6")))
        # a heap fit with no shift within 5 fps is rejected and says so (the report must not read "no GPU time lines")
        rfold = os.path.join(d, "runs", "Tester", "2026-12-04-GA4"); os.makedirs(rfold)
        with gzip.open(os.path.join(rfold, "eden_log.txt.gz"), "wt") as f:
            f.writelines(vi(12.0 + 5 * k, 300) for k in range(1, 13))
        with open(os.path.join(rfold, "heap.log"), "w") as f:
            for k in range(12):
                f.write("EDEN_VULKAN_FRAME frames=25 seconds=5.000000 fps=5.000 worst_ms=1 total=1 not_shown=0 clock_hz=60.0\n")
                f.write("EDEN_GPU_TIME wall_ms=5000.0 busy_ms=2000.0 submissions=10 max_ms=1.00 cumulative_ns=1\n")
        r5 = eglog.load(rfold)
        checks.append(("a rejected heap fit says so", (r5.gpu_align or "").startswith("heap fit rejected")
                       and all(w.gpu_ms_per_frame is None for w in r5.windows)))
        # stderr where every shift's correlation is positive or zero stays at the end (shift 0)
        pfold = os.path.join(d, "runs", "Tester", "2026-12-04-GA5"); os.makedirs(pfold)
        fr = [60, 70, 80, 90, 100, 110, 120, 130]   # rising: busy follows frames at every shift
        with gzip.open(os.path.join(pfold, "eden_log.txt.gz"), "wt") as f:
            f.writelines(vi(12.0 + 5 * (k + 1), n) for k, n in enumerate(fr))
        with open(os.path.join(pfold, "stderr.log"), "w") as f:
            f.writelines(f"EDEN_GPU_TIME wall_ms=5000.0 busy_ms={20.0 * n:.1f} submissions=10 max_ms=1.00\n" for n in fr)
        r6 = eglog.load(pfold)
        checks.append(("stderr with no negative correlation stays end-aligned",
                       "end-aligned" in (r6.gpu_align or "") and abs(r6.gpu_offset - (r6.windows[-1].t - 40.0)) < 0.01))
        bad = [n for n, ok in checks if not ok]
        for n, ok in checks: print(("ok  " if ok else "FAIL"), n)
        if bad:
            print("field", field, "late", late, "align", getattr(r, "gpu_align", None), r.gpu_offset)
        return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
