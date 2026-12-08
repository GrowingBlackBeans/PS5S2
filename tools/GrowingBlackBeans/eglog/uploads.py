#!/usr/bin/env python3
"""uploads.py: buffer upload bytes by stretch, from a186-gbb5's EDEN_UP_UPLOAD_BYTES lines (stderr).

    uploads.py show  RUNDIR [RUNDIR ...]   per run: MiB/s, MiB a frame, calls/s and the largest call, by stretch
    uploads.py lines RUNDIR                every line in one run, placed in time, with its stretch

Options: --json

Why (8 Dec 2026, register row S5, phase 6 gap 6). Every buffer the buffer cache fills from guest memory is copied
twice on its way to the GPU (guest -> staging, staging -> device; buffer_cache.h MappedUploadMemory). Reading guest
memory in place (S5) would save those copies: this says how many bytes they are. gbb5's line, from the uploading
thread, at most every 5 s (only while it uploads):

  EDEN_UP_UPLOAD_BYTES on: every 5 s
  EDEN_UP_UPLOAD_BYTES window_ms=W calls=C copies=K bytes=B largest=L mapped=M

Cautions:
  - **No time on the line.** Each line is placed at the t_s of the last RADV_PS5_MEMORY line before it (the app clock,
    whole seconds, as poolwalk.py), and covers the W ms before that. A line is given to the stretch that holds its
    middle. The stretches are stretch.py's (the scorer's walk and after-the-black windows; load between them).
  - **A line is written only when an upload happens after 5 s**: a quiet stretch can end inside a long window, so a
    rate is bytes over the windows' summed time, not over the stretch's length.
  - MiB a frame divides by eglog's median fps in the stretch.
"""

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memfree  # noqa: E402
import stretch  # noqa: E402

LINE = re.compile(r"^EDEN_UP_UPLOAD_BYTES window_ms=(\d+) calls=(\d+) copies=(\d+) bytes=(\d+) largest=(\d+) mapped=(\d)")
ON = re.compile(r"^EDEN_UP_UPLOAD_BYTES on:")
MIB = 1 << 20


def lines(rundir, spans=None):
    """Every line in one run, placed: t (end, app clock), from_t, stretch, and its numbers."""
    r = memfree.readings(rundir, whole=True)
    radv = r.get("radv", []) if isinstance(r, dict) else []
    path = memfree.stderr_of(rundir)
    spans = spans if spans is not None else stretch.stretches(rundir)
    out = {"run": os.path.basename(os.path.normpath(rundir)), "on": False, "lines": []}
    if not path:
        return out
    k = 0
    for i, line in enumerate(memfree.read_text(path).split("\n")):
        if ON.match(line):
            out["on"] = True
            continue
        m = LINE.match(line)
        if not m:
            continue
        while k < len(radv) and radv[k]["line"] < i:
            k += 1
        t = radv[k - 1]["t_s"] if k > 0 else None
        w, calls, copies, b, largest, mapped = (int(x) for x in m.groups())
        mid = t - w / 2000 if t is not None else None
        out["lines"].append({"t": t, "from_t": (t - w / 1000) if t is not None else None, "window_ms": w,
                             "calls": calls, "copies": copies, "bytes": b, "largest": largest, "mapped": mapped,
                             "stretch": stretch.which(mid, spans) if mid is not None else None})
    return out


def summarise(doc, fps=None):
    """By stretch: MiB/s over the windows' own time, MiB a frame, calls/s, the largest call, lines read."""
    fps = fps or {}
    row = {"run": doc["run"], "on": doc["on"], "lines": len(doc["lines"])}
    for n in stretch.NAMES:
        L = [x for x in doc["lines"] if x["stretch"] == n]
        secs = sum(x["window_ms"] for x in L) / 1000
        if not L or secs <= 0:
            row[n] = None
            continue
        rate = sum(x["bytes"] for x in L) / MIB / secs
        row[n] = {"lines": len(L), "mib_per_s": round(rate, 2), "calls_per_s": round(sum(x["calls"] for x in L) / secs, 1),
                  "largest_mib": round(max(x["largest"] for x in L) / MIB, 2),
                  "fps": fps.get(n), "mib_per_frame": round(rate / fps[n], 3) if fps.get(n) else None}
    return row


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("show", "lines"))
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "lines":
        doc = lines(a.runs[0])
        if a.json:
            print(json.dumps(doc, indent=1))
        else:
            print(f"{doc['run']}: {'on' if doc['on'] else 'NOT ON'}, {len(doc['lines'])} lines")
            for x in doc["lines"]:
                print(f"  t={x['t']!s:>5} {x['stretch'] or '-':6} {x['window_ms']:6d} ms  {x['bytes'] / MIB:9.1f} MiB  "
                      f"{x['calls']:6d} calls  largest {x['largest'] / MIB:.2f} MiB")
        return 0
    rows = []
    for r in a.runs:
        spans = stretch.stretches(r)
        rows.append(summarise(lines(r, spans), stretch.fps_by_stretch(r, spans)))
    print(json.dumps(rows, indent=1) if a.json else "\n".join(json.dumps(x) for x in rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
