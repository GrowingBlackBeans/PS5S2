#!/usr/bin/env python3
"""Which state did each start of a runner result run in? (27 Nov 2026, after the L7 redo split)

    python3 -I automation/state-check.py RESULT_FOLDER

For every run*/ folder: the booted script, the field's work per frame (median ring k words of the 5 s windows
from 90 to 140 s, the walk before the gate), the field fps over the same windows, and whether the gate (line 92)
was met. State, decided by the rule frozen before the reboot test (REDO-SPLIT-FINDING.md):
    FAST    median under 110k words  (the L7 redo's starts 1-14: 76-94k)
    normal  median 110k or more      (all 87 runner starts before 27 Nov, the redo's 15-22: 124-154k)
A start in the FAST state doesn't count for any batch. Read-only: it changes nothing.
"""
import glob, os, re, statistics, sys

sys.path.insert(0, os.path.expanduser("~/Desktop/work/gbb-tools/eglog"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # on the Pi: eglog.py copied beside this file
import eglog  # noqa: E402

THRESHOLD_K = 110


def check(d):
    err = open(os.path.join(d, "stderr.log"), errors="replace").read()
    script = (re.search(r"script=(\S+)", err) or [None, "?"])[1]
    gate = "met" if "wait_met line=92" in err else "MISSED" if "wait_timeout line=92" in err else "-"
    ws = [w for w in eglog.load(d).windows if w.ring_kwords_per_frame and 90 <= w.t <= 140]
    if not ws:
        return script, None, None, gate, "no field windows"
    ring = statistics.median(w.ring_kwords_per_frame for w in ws)
    fps = statistics.median(w.fps for w in ws)
    return script, ring, fps, gate, "FAST" if ring < THRESHOLD_K else "normal"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    runs = sorted(glob.glob(os.path.join(sys.argv[1], "run*")),
                  key=lambda p: int(re.search(r"run(\d+)", os.path.basename(p)).group(1)))
    fast = 0
    for d in runs:
        try:
            script, ring, fps, gate, state = check(d)
        except FileNotFoundError as e:
            print(f"{os.path.basename(d):28s} missing {os.path.basename(e.filename)}")
            continue
        fast += state == "FAST"
        r = f"{ring:5.0f}k" if ring is not None else "    -"
        f = f"{fps:5.1f}" if fps is not None else "    -"
        print(f"{os.path.basename(d):28s} {state:7s} field {r} words  {f} fps  gate {gate:6s}  {script}")
    print(f"\n{fast} of {len(runs)} FAST" + ("  -> these starts don't count; stop before the next batch" if fast else ""))


if __name__ == "__main__":
    main()
