#!/usr/bin/env python3
"""threadcpu.py: the GPU threads' own CPU time by stretch, from a186-gbb5's EDEN_UP_GPU_THREAD_CPU lines (heap.log).

    threadcpu.py show  RUNDIR [RUNDIR ...]   per run and thread (GPU, GPUBack, VulkanWorker): busy share, CPU ms a
                                             second and a frame, by stretch
    threadcpu.py lines RUNDIR                every line in one run, placed in time, with its stretch

Options: --json  --origin S (the threads' clock origin on the app clock; default: eden_log's EDEN_GUEST_START)

Why (8 Dec 2026, register rows F3 and F5, phase 6 gap 1). The back's ~30-37 ms a frame was inferred from waits and
spans; a thread's own CPU clock says how much of each second it actually ran. On this firmware a thread can read only
its own clock, so each of the three loops prints for itself (headless/performance.cpp eden_thread_cpu_tick), at most
every 5 s, on stdout (heap.log):

  EDEN_UP_GPU_THREAD_CPU on: name=N (every 5 s on this thread)
  EDEN_UP_GPU_THREAD_CPU name=N cpu_ms=C wall_ms=W calls=K

Cautions:
  - **heap.log has no clock.** Each thread's lines are placed by a running sum of its own wall_ms from its "on" line,
    and that line is put at --origin (default the guest's start, the first stamp the scorer uses). The threads start
    within a few seconds of it (the sampler counts from the same start), so a time here is good to a few seconds:
    enough for stretches a minute or more long, not for single frames.
  - A thread that waited a long time prints when it next runs: one line can span more than 5 s, and is given to the
    stretch that holds its middle.
  - cpu_ms=-1: the firmware's own-clock check failed (EDEN_PERF_OWNER_CLOCK_CHECK); those lines are left out and
    counted.
  - CPU ms a frame divides by eglog's median fps in the stretch.
"""

import argparse
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probes  # noqa: E402
import stretch  # noqa: E402

LINE = re.compile(r"^EDEN_UP_GPU_THREAD_CPU name=(\S+) cpu_ms=(-?\d+) wall_ms=(\d+) calls=(\d+)")
ON = re.compile(r"^EDEN_UP_GPU_THREAD_CPU on: name=(\S+)")
THREADS = ("GPU", "GPUBack", "VulkanWorker")


def lines(rundir, spans=None, origin=None):
    """Every line in one run, placed per thread: t (end), from_t, stretch, cpu_ms, wall_ms, calls."""
    d = pathlib.Path(rundir)
    spans = spans if spans is not None else stretch.stretches(rundir)
    t0 = origin if origin is not None else spans.get("guest_start", 0.0)
    clock = {}
    out = {"run": d.name, "origin": t0, "on": [], "bad_clock": 0, "unplaced": 0, "lines": []}
    for line in probes._read(d, "heap.log").split("\n"):
        m = ON.match(line)
        if m:
            out["on"].append(m.group(1))
            clock[m.group(1)] = t0
            continue
        m = LINE.match(line)
        if not m:
            continue
        name, cpu, wall, calls = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        if name not in clock:   # no "on" line seen for it: it can't be placed
            out["unplaced"] += 1
            continue
        start = clock[name]
        clock[name] = start + wall / 1000
        if cpu < 0:
            out["bad_clock"] += 1
            continue
        mid = start + wall / 2000
        out["lines"].append({"thread": name, "from_t": round(start, 3), "t": round(clock[name], 3), "cpu_ms": cpu,
                             "wall_ms": wall, "calls": calls, "stretch": stretch.which(mid, spans)})
    return out


def summarise(doc, fps=None):
    """Per thread and stretch: busy share (CPU over wall), CPU ms a second, CPU ms a frame, lines read."""
    fps = fps or {}
    row = {"run": doc["run"], "threads_on": sorted(set(doc["on"])), "bad_clock": doc["bad_clock"],
           "unplaced": doc["unplaced"]}
    for th in THREADS:
        row[th] = {}
        for n in stretch.NAMES:
            L = [x for x in doc["lines"] if x["thread"] == th and x["stretch"] == n]
            wall = sum(x["wall_ms"] for x in L)
            if not L or wall <= 0:
                row[th][n] = None
                continue
            per_s = 1000 * sum(x["cpu_ms"] for x in L) / wall
            row[th][n] = {"lines": len(L), "busy_share": round(per_s / 1000, 3), "cpu_ms_per_s": round(per_s, 1),
                          "fps": fps.get(n), "cpu_ms_per_frame": round(per_s / fps[n], 1) if fps.get(n) else None}
    return row


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("show", "lines"))
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--origin", type=float)
    a = ap.parse_args(argv)
    if a.cmd == "lines":
        doc = lines(a.runs[0], origin=a.origin)
        if a.json:
            print(json.dumps(doc, indent=1))
        else:
            print(f"{doc['run']}: threads on {sorted(set(doc['on']))}, origin {doc['origin']} s, "
                  f"{len(doc['lines'])} lines ({doc['bad_clock']} with no clock, {doc['unplaced']} unplaced)")
            for x in doc["lines"]:
                print(f"  {x['thread']:12} {x['from_t']:7.1f}-{x['t']:7.1f} s {x['stretch'] or '-':6} "
                      f"cpu {x['cpu_ms']:5d} of {x['wall_ms']:5d} ms")
        return 0
    rows = []
    for r in a.runs:
        spans = stretch.stretches(r)
        rows.append(summarise(lines(r, spans, a.origin), stretch.fps_by_stretch(r, spans)))
    print(json.dumps(rows, indent=1) if a.json else "\n".join(json.dumps(x) for x in rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
