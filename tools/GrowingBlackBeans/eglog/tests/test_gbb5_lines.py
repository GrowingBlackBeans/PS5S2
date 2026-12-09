#!/usr/bin/env python3
"""Tests for uploads.py and threadcpu.py (a186-gbb5's lines), on synthetic run folders whose lines are built from the
format strings in gbb5's own eboot when it's on this machine (else from the source's). Run:
python3 tests/test_gbb5_lines.py."""
import os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import stretch, threadcpu, uploads  # noqa: E402

# Optional, from the environment (skipped when unset): gbb5's eboot.bin, and any alpha field-route control's run folder.
EBOOT = os.environ.get("GBB5_EBOOT", "")
CONTROL = os.environ.get("GBB_CONTROL_RUN", "")
SRC = {  # as written in 1310 and headless/performance.cpp (a186-gbb5)
    "up_on": "EDEN_UP_UPLOAD_BYTES on: every 5 s\n",
    "up": "EDEN_UP_UPLOAD_BYTES window_ms=%lld calls=%llu copies=%llu bytes=%llu largest=%llu mapped=%d\n",
    "th_on": "EDEN_UP_GPU_THREAD_CPU on: name=%s (every 5 s on this thread)\n",
    "th": "EDEN_UP_GPU_THREAD_CPU name=%s cpu_ms=%lld wall_ms=%lld calls=%lld\n",
}


def formats():
    """The format strings from the eboot if present (one per kind), else the source's."""
    if not EBOOT or not os.path.exists(EBOOT):
        return SRC, "source"
    s = subprocess.run(["strings", "-a", EBOOT], capture_output=True, text=True).stdout.split("\n")
    got = {}
    for k, v in SRC.items():
        head = v.split("%")[0].split(" (")[0].rstrip("\n")
        hits = [x for x in s if x.startswith(head)]
        got[k] = (hits[0] + "\n") if hits else None
    return got, "eboot"


def c_printf(fmt, *args):
    return re.sub(r"%(lld|llu|d|s)", lambda m, it=iter(args): str(next(it)), fmt)


def main():
    F, where = formats()
    checks = [("format strings found in the " + where, all(F.values()))]
    if not all(F.values()):
        print("FAIL format strings missing:", [k for k, v in F.items() if not v]); return 1
    checks.append(("eboot's formats are the source's", F == SRC or where == "source"))
    spans = {"walk": (90.0, 160.0), "load": (160.0, 250.0), "after": (250.0, 470.0), "guest_start": 4.0}

    # uploads: stderr with driver lines for the clock
    d = tempfile.mkdtemp()
    R = "RADV_PS5_MEMORY t_s={} pool_mib=12352 available_mib=900 driver_mib=900 retired_mib=0"
    st_lines = [R.format(95), F["up_on"].rstrip("\n"),
                R.format(120), c_printf(F["up"], 5000, 100, 300, 50 << 20, 4 << 20, 1).rstrip("\n"),   # walk (mid 117.5)
                R.format(130), c_printf(F["up"], 10000, 50, 60, 20 << 20, 8 << 20, 1).rstrip("\n"),  # walk (mid 125)
                R.format(200), c_printf(F["up"], 5000, 900, 2000, 500 << 20, 64 << 20, 1).rstrip("\n"),  # load
                R.format(300), c_printf(F["up"], 5000, 10, 10, 1 << 20, 1 << 20, 1).rstrip("\n")]   # after
    open(os.path.join(d, "stderr.log"), "w").write("\n".join(st_lines) + "\n")
    u = uploads.lines(d, spans)
    us = uploads.summarise(u, {"walk": 20.0, "load": None, "after": 14.0})
    checks += [
        ("uploads: on line and four lines", u["on"] and len(u["lines"]) == 4),
        ("uploads: placed at the last driver line", [x["t"] for x in u["lines"]] == [120, 130, 200, 300]),
        ("uploads: stretches by the line's middle", [x["stretch"] for x in u["lines"]] == ["walk", "walk", "load", "after"]),
        ("uploads: walk rate over the windows' own time", us["walk"]["mib_per_s"] == round(70 / 15, 2)),
        ("uploads: per frame by the stretch's fps", us["walk"]["mib_per_frame"] == round(70 / 15 / 20, 3)),
        ("uploads: no fps, no per-frame", us["load"]["mib_per_frame"] is None and us["load"]["mib_per_s"] == 100.0),
        ("uploads: largest and calls", us["load"]["largest_mib"] == 64.0 and us["walk"]["calls_per_s"] == 10.0),
    ]

    # threadcpu: heap.log, a running clock per thread from its on line
    d2 = tempfile.mkdtemp()
    hp = [c_printf(F["th_on"], "GPUBack").rstrip("\n"), c_printf(F["th_on"], "GPU").rstrip("\n"),
          "EDEN_PERF_IDLE c0=1 c1=1 c2=1 c3=1 c4=1 c5=1"]
    for k in range(40):   # 40 x 5 s from 4.0: 4-204 s
        hp.append(c_printf(F["th"], "GPUBack", 3000 if k < 31 else 4000, 5000, 100).rstrip("\n"))
        hp.append(c_printf(F["th"], "GPU", 1000, 5000, 50).rstrip("\n"))
    hp.append(c_printf(F["th"], "GPU", -1, 5000, 1).rstrip("\n"))
    hp.append(c_printf(F["th"], "VulkanWorker", 500, 5000, 9).rstrip("\n"))   # no on line: unplaced
    open(os.path.join(d2, "heap.log"), "w").write("\n".join(hp) + "\n")
    t = threadcpu.lines(d2, spans)
    ts = threadcpu.summarise(t, {"walk": 18.5, "load": 10.0, "after": None})
    back = [x for x in t["lines"] if x["thread"] == "GPUBack"]
    checks += [
        ("threads: on lines read", sorted(t["on"]) == ["GPU", "GPUBack"]),
        ("threads: running clock from the origin", back[0]["from_t"] == 4.0 and back[-1]["t"] == 204.0),
        ("threads: a failed clock is left out and counted", t["bad_clock"] == 1),
        ("threads: a thread with no on line is unplaced", t["unplaced"] == 1),
        ("threads: walk busy share", ts["GPUBack"]["walk"]["busy_share"] == 0.6),
        ("threads: walk ms a frame", ts["GPUBack"]["walk"]["cpu_ms_per_frame"] == round(600 / 18.5, 1)),
        ("threads: load mixes the two rates by time", ts["GPUBack"]["load"]["cpu_ms_per_s"] > 600),
        ("threads: front busy 0.2", ts["GPU"]["walk"]["busy_share"] == 0.2),
        ("threads: nothing after 204 s", ts["GPUBack"]["after"] is None),
        ("threads: --origin moves the clock", threadcpu.lines(d2, spans, origin=10.0)["lines"][0]["from_t"] == 10.0),
    ]

    # a real alpha control: the stretches come out, and both readers find nothing without crashing
    if CONTROL and os.path.exists(CONTROL):
        sp = stretch.stretches(CONTROL)
        checks += [("real control: three stretches in order", all(k in sp for k in stretch.NAMES) and
                    sp["walk"][1] <= sp["load"][0] + 1e-6 and sp["load"][1] == sp["after"][0]),
                   ("real control: no gbb5 lines, no crash", not uploads.lines(CONTROL, sp)["on"] and
                    threadcpu.lines(CONTROL, sp)["lines"] == [])]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    print(f"{len(checks) - len(bad)} of {len(checks)} pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
