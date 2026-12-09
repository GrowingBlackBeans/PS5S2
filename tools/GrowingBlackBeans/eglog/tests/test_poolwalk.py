#!/usr/bin/env python3
"""Tests for poolwalk.py on a synthetic run folder. Run: python3 tests/test_poolwalk.py."""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import poolwalk  # noqa: E402

WALK = ("EDEN_REFUSED_POOL 12352 MiB in all, {lb}{free} MiB free in {pieces} blocks after 99 questions: the largest "
        "{largest} MiB, {m2} MiB in blocks of 2 MiB or more, {m16} MiB of 16 MiB or more; the guest's reserve holds "
        "44 of 64 MiB, 0 writes wait for a block; the kernel maps 9693 MiB")
RADV = "RADV_PS5_MEMORY t_s={t} pool_mib=12352 available_mib={a} driver_mib=900 retired_mib=0"


def main():
    lines = [
        RADV.format(t=100, a=1200),
        WALK.format(lb="", free=500, pieces=40, largest=64, m2=300, m16=128),    # before the black: -60..0 bin
        RADV.format(t=150, a=1100),                                              # the black is here (last before marker)
        "[EglantinePS5] test: EDEN_TEST wait_met line=92 at=120.0 score=-11 looks=17",
        RADV.format(t=170, a=0),
        WALK.format(lb="", free=99, pieces=525, largest=0, m2=0, m16=0),         # 20 s after the black
        WALK.format(lb="at least ", free=1, pieces=124, largest=0, m2=0, m16=0),  # same second, a lower bound
        RADV.format(t=200, a=30),
        WALK.format(lb="", free=60, pieces=300, largest=1, m2=0, m16=0),         # 50 s after
    ]
    d = tempfile.mkdtemp()
    with open(os.path.join(d, "stderr.log"), "w") as f:
        f.write("\n".join(lines) + "\n")
    w = poolwalk.walks(d)
    s = poolwalk.summarise(w)
    b = {(r["from_s"], r["to_s"]): r for r in poolwalk.bins([w])}
    checks = [
        ("four walks", len(w["walks"]) == 4),
        ("black from memfree", w["black_t_s"] == 150),
        ("time from the black", [x["t_from_black_s"] for x in w["walks"]] == [-50, 20, 20, 50]),
        ("lower bound read", [x["lower_bound"] for x in w["walks"]] == [False, False, True, False]),
        ("fields", w["walks"][1]["pieces"] == 525 and w["walks"][0]["from_16_mib"] == 128),
        ("summary: after the black", s["after_black"] == 3 and s["first_t"] == 20 and s["first_free"] == 99),
        ("summary: the worst", s["worst_free"] == 1 and s["worst_pieces"] == 124),
        ("bin before the black", b[(-60, 0)]["runs"] == 1 and b[(-60, 0)]["free_mib"] == 500),
        ("bin 0-30 is the run's median", b[(0, 30)]["free_mib"] == 50 and b[(0, 30)]["pieces"] == 324.5),
        ("empty bin", b[(120, 300)]["runs"] == 0),
        ("share", b[(-60, 0)]["share_in_2mib_pieces"] == 0.6),
    ]
    # review of #92: a walk printed after the last driver line but before the marker is before the black
    lines2 = [RADV.format(t=150, a=1100), WALK.format(lb="", free=400, pieces=30, largest=64, m2=200, m16=128),
              "[EglantinePS5] test: EDEN_TEST wait_met line=92 at=120.0 score=-11 looks=17",
              WALK.format(lb="", free=80, pieces=500, largest=0, m2=0, m16=0)]
    d2 = tempfile.mkdtemp()
    with open(os.path.join(d2, "stderr.log"), "w") as f:
        f.write("\n".join(lines2) + "\n")
    w2 = poolwalk.walks(d2)
    s2 = poolwalk.summarise(w2)
    b2 = {(r["from_s"], r["to_s"]): r for r in poolwalk.bins([w2])}
    checks += [
        ("same second as the black, before the marker: before", [x["before_black"] for x in w2["walks"]] == [True, False]
         and [x["t_from_black_s"] for x in w2["walks"]] == [0, 0]),
        ("summary counts only the walk after the marker", s2["after_black"] == 1 and s2["first_free"] == 80),
        ("bins: before-marker walk in the bin ending at 0", b2[(-60, 0)]["free_mib"] == 400 and b2[(0, 30)]["free_mib"] == 80),
    ]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
