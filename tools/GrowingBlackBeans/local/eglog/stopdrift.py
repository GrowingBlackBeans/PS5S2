#!/usr/bin/env python3
"""stopdrift.py RUNDIR [RUNDIR ...] -- per-stop ring words a frame across runs, and the spread.

Decision rule (STOPS.md, KS1-3): ring words a frame at the same stop repeat within 0.7-2.3% across
scripted starts. A spread over about 3% means it was not the same view, so those runs cannot be pooled.
Runs are matched stop by stop in the order anatomy.py finds them (1-4 = A-D).
"""
import subprocess, sys, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = "ABCD"


def stops(run):
    out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "anatomy.py"), "stops", run],
                         capture_output=True, text=True).stdout
    rows = []
    for line in out.splitlines():
        f = line.split()
        if len(f) >= 9 and f[0].isdigit():
            rows.append({"fps": float(f[4]), "ring": float(f[5].replace(",", "")),
                         "back": float(f[6]), "gpu": float(f[7])})
    return rows


def main(runs):
    data = {os.path.basename(r.rstrip("/")): stops(r) for r in runs}
    for name, rows in data.items():
        if len(rows) != 4:
            print(f"warning: {name} gave {len(rows)} stops, not 4")
    print(f"{'stop':5} " + " ".join(f"{n:>22}" for n in data) + f" {'spread':>8}  verdict")
    for i in range(4):
        vals, cells = [], []
        for name, rows in data.items():
            if i < len(rows):
                r = rows[i]; vals.append(r["ring"])
                cells.append(f"{r['ring']:>10,.0f} {r['fps']:>5.1f}fps")
            else:
                cells.append(f"{'-':>22}")
        if len(vals) < 2:
            print(f"{NAMES[i]:5} " + " ".join(cells) + "   (one run only)"); continue
        spread = (max(vals) - min(vals)) / st.mean(vals) * 100
        verdict = "same view" if spread <= 3 else "NOT the same view -- do not pool"
        print(f"{NAMES[i]:5} " + " ".join(cells) + f" {spread:7.1f}%  {verdict}")
    print()
    print("columns: ring words a frame, and fps, per run. Spread is (max-min)/mean across the runs shown.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
