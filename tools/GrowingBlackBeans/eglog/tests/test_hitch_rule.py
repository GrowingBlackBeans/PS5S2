#!/usr/bin/env python3
"""eglog's hitch rule (4 Dec 2026). Run: python3 tests/test_hitch_rule.py (exit 0 = pass). Standard library.

A full-wait run: a 14 fps stretch (71 ms frames, fence 55 ms) whose worst frames reach 100 ms, one spike of 400 ms,
one window with a 900 ms frame and 60 frames (a stall or a short load), and one window whose fence jumps to 120 ms.
The relative rule (>= 100 ms and >= 2x the window's mean without its worst frame) must not call the 100 ms frames hitches, must report the spike and the 900 ms window, and must name
"GPU thread behind" only for the fence jump.
"""
import gzip, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import eglog  # noqa: E402


def line(t, frames, worst, fence):
    fps = frames / 5.0
    return (f"[{t:12.6f}] Service <Info> core/hle/service/nx2_gsv.h:2171:PresentClientBuffer: nx2:vi2 5 s: {frames} frames, "
            f"{fps:.1f} fps, mean {1000 / fps:.1f} ms, 1% low {worst:.1f} ms, worst {worst:.1f} ms, fence {fence:.1f} ms\n")


def main():
    L, t = [], 30.0
    for _ in range(4): L.append(line(t, 300, 20, 0)); t += 5            # menu
    for _ in range(8): L.append(line(t, 70, 100, 55)); t += 5           # steady 71 ms frames, worst 100: not hitches
    spike = t; L.append(line(t, 70, 400, 55)); t += 5                   # a real spike
    stall = t; L.append(line(t, 60, 900, 55)); t += 5                   # a 900 ms frame in a busy window
    jump = t; L.append(line(t, 40, 400, 120)); t += 5                   # the wait jumps well above the run's usual (125 ms frames: limit 312)
    for _ in range(4): L.append(line(t, 70, 95, 55)); t += 5
    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "runs", "Tester", "2026-12-04-HR1")
        os.makedirs(folder)
        with gzip.open(os.path.join(folder, "eden_log.txt.gz"), "wt") as f: f.writelines(L)
        open(os.path.join(folder, "env.txt"), "w").write("EDEN_NX2_FRAMES_AHEAD=0\n")
        r = eglog.load(folder)
        h = {round(x["t"], 1): x for x in r.hitches()}
        old = r.hitches(relative=False)
        checks = [
            ("steady 100 ms frames aren't hitches", not any(abs(k - s) < 0.1 for k in h for s in [w.t for w in r.windows if w.worst_ms == 100])),
            ("the 400 ms spike is a hitch", round(spike, 1) in h),
            ("the 900 ms window is reported", round(stall, 1) in h and h[round(stall, 1)]["cause"].startswith("stall or short load")),
            ("GPU behind only at the fence jump", [k for k, x in h.items() if x["cause"].startswith("GPU thread behind")] == [round(jump, 1)]),
            ("relative=False is the old rule exactly", [round(x["t"], 1) for x in old] == [round(w.t, 1) for w in r.windows if w.kind == "play" and w.worst_ms >= 100]
                and all(x["cause"] in ("unattributed",) or x["cause"].startswith(("shaders", "GPU thread behind (fence wait >= 20")) for x in old)),
        ]
        # review of #66: a slow window's hitch still counts; a stall with few frames is reported; few play windows
        L2, t = [], 30.0
        for _ in range(4): L2.append(line(t, 300, 20, 0)); t += 5
        slow = t; L2.append(line(t, 40, 280, 30)); t += 5                   # 8 fps, worst 280 ms
        few = t; L2.append(line(t, 25, 1500, 30)); t += 5                   # 25 frames, a 1.5 s stall
        alone = t; L2.append(line(t, 70, 400, 150)); t += 5                 # wait 150 ms: behind, whatever the usual
        f2 = os.path.join(d, "runs", "Tester", "2026-12-04-HR2"); os.makedirs(f2)
        with gzip.open(os.path.join(f2, "eden_log.txt.gz"), "wt") as f: f.writelines(L2)
        open(os.path.join(f2, "env.txt"), "w").write("EDEN_NX2_FRAMES_AHEAD=0\n")
        h2 = {round(x["t"], 1): x for x in eglog.load(f2).hitches()}
        checks += [
            ("a 280 ms frame in an 8 fps window counts", round(slow, 1) in h2),
            ("a stall with 25 frames is reported", round(few, 1) in h2 and h2[round(few, 1)]["cause"].startswith("stall or short load")),
            ("a 150 ms wait is 'behind' even with few play windows", round(alone, 1) in h2 and h2[round(alone, 1)]["cause"].startswith("GPU thread behind")),
        ]
        bad = [n for n, ok in checks if not ok]
        for n, ok in checks: print(("ok  " if ok else "FAIL"), n)
        if bad: print(h)
        return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
