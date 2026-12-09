#!/usr/bin/env python3
"""memfree's median is the true median (review of #92: it was the upper middle for an even count).
Run: python3 -I tests/test_memfree_median.py"""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import memfree  # noqa: E402

RADV = "RADV_PS5_MEMORY t_s={t} pool_mib=12352 available_mib={a} driver_mib=900 retired_mib=0"


def main():
    d = tempfile.mkdtemp()
    lines = [RADV.format(t=100, a=1200), "[EglantinePS5] test: EDEN_TEST wait_met line=92 at=120.0 score=-11 looks=17"]
    lines += [RADV.format(t=110 + i, a=a) for i, a in enumerate((40, 10, 30, 20))]   # even count: median 25
    with open(os.path.join(d, "stderr.log"), "w") as f:
        f.write("\n".join(lines) + "\n")
    r = memfree.readings(d)
    s = memfree.summarise(r)
    checks = [
        ("the marker's line is kept", r["load_marker_line"] == 1),
        ("even count: the mean of the two middle values", s["median_mib"] == 25),
        ("at the black unchanged", s["at_black"]["available_mib"] == 1200),
    ]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    print(f"{sum(ok for _, ok in checks)} of {len(checks)} pass")
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
