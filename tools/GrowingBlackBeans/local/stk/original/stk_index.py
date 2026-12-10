#!/usr/bin/env python3
"""Batch indexer (stk_index.py) producing a standardized scores.csv table.

Scans specified roots (defaulting to the local build-artifacts and audit run
directories), scores each run directory with stk_score.score_run, and writes
scores.csv sorted by firmware, settings_profile, route, and run_id.
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
from pathlib import Path

from stk_score import DEFAULT_ALPHA_ENV, score_run

DEFAULT_ROOTS = [
    "~/antigravity/eglantineps5-build-artifacts/runs-9.40",
    "~/antigravity/eglantineps5-build-artifacts/runs-13.60",
    "~/antigravity/eglantineps5-build-artifacts/tracks",
    "~/antigravity/ocarina-ps5-audit/tracks",
]


def discover_runs(roots: list[str]) -> list[Path]:
    seen_real: set[Path] = set()
    runs: list[Path] = []
    for root in roots:
        rp = Path(root)
        if not rp.exists():
            continue
        for cur, _dirs, files in os.walk(rp):
            if "eden_log.txt" in files or "stderr.log" in files:
                p = Path(cur).resolve()
                if p not in seen_real:
                    seen_real.add(p)
                    runs.append(p)
    return sorted(runs)


def build_index(roots: list[str], out_csv: Path, alpha_env: str) -> list[dict]:
    run_dirs = discover_runs(roots)
    rows = [score_run(d, alpha_env) for d in run_dirs]
    rows.sort(
        key=lambda r: (
            str(r.get("firmware") or "zz"),
            str(r.get("settings_profile") or "zz"),
            str(r.get("route") or "zz"),
            str(r.get("run_id") or ""),
        )
    )
    if rows:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        with out_csv.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
    return rows


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Build standardized scores.csv across saved runs.")
    ap.add_argument("--roots", nargs="*", default=DEFAULT_ROOTS)
    ap.add_argument(
        "--out",
        default=str(Path(__file__).resolve().parent / "scores.csv"),
        help="Output CSV path",
    )
    ap.add_argument("--alpha-env", default=DEFAULT_ALPHA_ENV)
    args = ap.parse_args(argv)

    rows = build_index(args.roots, Path(args.out), args.alpha_env)
    print(f"Wrote {len(rows)} rows to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
