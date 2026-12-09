#!/usr/bin/env python3
"""poolwalk.py: the pool's free space by piece, from the walk the alpha prints at a refusal.

    poolwalk.py show  RUNDIR [RUNDIR ...]   per run: walks after the black, and the state at the first and the worst
    poolwalk.py walks RUNDIR                every walk in one run, in order, with its time from the black
    poolwalk.py bins  RUNDIR [RUNDIR ...]   medians over runs, by time from the black (the corpus view)

Options: --load-line N (default 92)  --json (one JSON document on stdout instead of the table)

Why (8 Dec 2026, phase 6 gap 8, register row S1). How much of the pool is free is not the question at the wall;
how it is broken up is. At each refusal the alpha walks the free space (`headless/performance.cpp`, ReportPool):

  EDEN_REFUSED_POOL 12352 MiB in all, [at least ]F MiB free in B blocks after Q questions: the largest L MiB,
  M2 MiB in blocks of 2 MiB or more, M16 MiB of 16 MiB or more; the guest's reserve holds H of T MiB, W writes
  wait for a block; the kernel maps K MiB

"at least" means the walk stopped at 4,096 questions or a full list, so F, B and the two shares are lower bounds.

Cautions:
  - **It prints only at refusals, and it is throttled** like the other refusal lines (LOGS.md): a run's walks are a
    sample of its refusals, never a count of them. Count refusals with the scorer's `graphics_refusals`.
  - **The line carries no time.** Each walk is placed at the `t_s` of the last `RADV_PS5_MEMORY` line printed before
    it (the app clock, whole seconds), so a time here is good to a few seconds. The black is memfree's: the last
    driver line before the route's `wait_met line=92` (memfree.readings, "at_black").
  - A run with no refusal has no walk. That is not "no fragmentation"; it is no reading.

File choice, the clock and the black come from memfree.py (imported, not copied), crash copies included.
"""

import argparse
import json
import os
import re
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memfree  # noqa: E402

WALK = re.compile(
    r"^EDEN_REFUSED_POOL (\d+) MiB in all, (at least )?(\d+) MiB free in (\d+) blocks after (\d+) questions: "
    r"the largest (\d+) MiB, (\d+) MiB in blocks of 2 MiB or more, (\d+) MiB of 16 MiB or more; "
    r"the guest's reserve holds (\d+) of (\d+) MiB, (\d+) writes wait for a block; the kernel maps (\d+) MiB"
)
BINS = [(-60, 0), (0, 30), (30, 60), (60, 120), (120, 300), (300, 900)]
FIELDS = ("free_mib", "pieces", "largest_mib", "from_2_mib", "from_16_mib")


def walks(rundir, load_line=92):
    """Every walk in one run folder, in log order, each with its app-clock time and time from the black."""
    r = memfree.readings(rundir, load_line=load_line, whole=True)
    if "error" in r and r.get("stderr") is None:
        return r
    name = r["stderr"]
    path = os.path.join(rundir, name) if name.startswith("crash-") else memfree.stderr_of(rundir)
    radv = r.get("radv", [])
    black = (r.get("at_black") or {}).get("t_s")
    # review of #92: a walk printed after the last driver line but before the marker shares the black's time
    # (t_from_black 0); the log order, not the clock, says it came before the black
    mark_line = r.get("load_marker_line")
    out = {"run": r["run"], "stderr": name, "black_t_s": black, "load_marker_found": r["load_marker_found"],
           "walks": []}
    k = 0
    for i, line in enumerate(memfree.read_text(path).split("\n")):
        m = WALK.match(line)
        if not m:
            continue
        while k < len(radv) and radv[k]["line"] < i:
            k += 1
        t = radv[k - 1]["t_s"] if k > 0 else None
        g = [int(x) if x and x.isdigit() else x for x in m.groups()]
        out["walks"].append({
            "line": i, "t_s": t, "t_from_black_s": (t - black) if (t is not None and black is not None) else None,
            "before_black": mark_line is not None and i < mark_line,
            "pool_mib": g[0], "lower_bound": bool(m.group(2)), "free_mib": g[2], "pieces": g[3], "questions": g[4],
            "largest_mib": g[5], "from_2_mib": g[6], "from_16_mib": g[7], "reserve_held_mib": g[8],
            "reserve_target_mib": g[9], "writes_waiting": g[10], "kernel_maps_mib": g[11]})
    return out


def in_bin(x, lo, hi):
    """Is walk x in [lo, hi) s from the black? A walk printed before the marker is never after the black, even at
    t_from_black 0; it falls in the bin that ends at 0 (review of #92)."""
    t = x["t_from_black_s"]
    if t is None:
        return False
    if x.get("before_black") and t >= 0:
        return hi == 0
    return lo <= t < hi


def summarise(w):
    """One row per run: walks after the black; the first after it, and the one with the least free."""
    after = [x for x in w.get("walks", []) if in_bin(x, 0, float("inf"))]
    row = {"run": w["run"], "walks": len(w.get("walks", [])), "after_black": len(after),
           "black_t_s": w.get("black_t_s")}
    if after:
        first, worst = after[0], min(after, key=lambda x: x["free_mib"])
        row.update({"first_t": first["t_from_black_s"], "first_free": first["free_mib"],
                    "first_pieces": first["pieces"], "first_largest": first["largest_mib"],
                    "worst_t": worst["t_from_black_s"], "worst_free": worst["free_mib"],
                    "worst_pieces": worst["pieces"], "worst_largest": worst["largest_mib"],
                    "share_in_2mib_pieces": round(sum(x["from_2_mib"] for x in after) /
                                                  max(1, sum(x["free_mib"] for x in after)), 3)})
    return row


def bins(all_walks):
    """Medians over runs (each run's median walk in the bin first), by time from the black."""
    out = []
    for lo, hi in BINS:
        per_run = []
        for w in all_walks:
            xs = [x for x in w.get("walks", []) if in_bin(x, lo, hi)]
            if xs:
                per_run.append({f: st.median(x[f] for x in xs) for f in FIELDS})
        row = {"from_s": lo, "to_s": hi, "runs": len(per_run)}
        if per_run:
            row.update({f: st.median(p[f] for p in per_run) for f in FIELDS})
            row["share_in_2mib_pieces"] = round(row["from_2_mib"] / row["free_mib"], 3) if row["free_mib"] else 0.0
        out.append(row)
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("show", "walks", "bins"))
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--load-line", type=int, default=92)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    W = [walks(r, a.load_line) for r in a.runs]
    if a.cmd == "walks":
        doc = W[0]
        if a.json:
            print(json.dumps(doc, indent=1))
        else:
            print(f"{doc['run']}: black at {doc.get('black_t_s')} s (app clock); {len(doc.get('walks', []))} walks")
            for x in doc.get("walks", []):
                print(f"  {x['t_from_black_s']!s:>5} s  free {'≥' if x['lower_bound'] else ''}{x['free_mib']:5d} MiB in "
                      f"{x['pieces']:5d} pieces, largest {x['largest_mib']:4d}, in 2 MiB+ {x['from_2_mib']:5d}, "
                      f"16 MiB+ {x['from_16_mib']:5d}")
        return 0
    if a.cmd == "show":
        rows = [summarise(w) for w in W]
        if a.json:
            print(json.dumps(rows, indent=1))
        else:
            for r in rows:
                print(json.dumps(r))
        return 0
    rows = bins(W)
    if a.json:
        print(json.dumps({"runs": len(W), "runs_with_walks": sum(1 for w in W if w.get("walks")), "bins": rows},
                         indent=1))
    else:
        print(f"{len(W)} runs, {sum(1 for w in W if w.get('walks'))} with walks")
        for r in rows:
            print(json.dumps(r))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
