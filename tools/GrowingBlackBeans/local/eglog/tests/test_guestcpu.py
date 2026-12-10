#!/usr/bin/env python3
"""A synthetic test for guestcpu.py (ported from the 9C read, 9 Dec). Checks heap.log parsing, the placement of blocks on
eglog's 5 s windows by the fps sequence, the walk-only sums per frame, walk_s, the thread groups and the permutation p.
Run: python3 -I tests/test_guestcpu.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import guestcpu  # noqa: E402


def main():
    fps = [30, 31, 18, 19, 20, 18, 60, 12]          # one block per 5 s; the walk is blocks 2-5
    heap = ["EDEN_HEAP something before the first block"]
    for i, f in enumerate(fps):
        heap.append("EDEN_VULKAN_FRAME frames=%d seconds=5.0 fps=%.1f" % (f * 5, f))
        heap.append("EDEN_GUEST_RUN 86=%d/3 150=%d/9 160=%d/9 200=7/1" % (100 + i, 300, 200))
        heap.append("EDEN_PERF_IDLE cpu0=%d cpu1=%d" % (500, 500))
    blocks = guestcpu.heap_blocks(heap)
    # eglog's windows start two blocks later than heap.log (k = 2): window i holds block i + 2
    wins = [(100.0 + 5 * i, float(f)) for i, f in enumerate(fps[2:])]
    k, gap = guestcpu.place(blocks, wins)
    m, n, g = guestcpu.walk_cpu(blocks, wins, (100.0, 115.0))   # windows 0-3 -> blocks 2-5
    sel = blocks[2:6]
    fr = sum(b['frames'] for b in sel)
    want_guest = sum(100 + i + 300 + 200 + 7 for i in range(2, 6)) / fr
    checks = [
        ("8 blocks read, guest and idle on each", len(blocks) == 8 and all('guest' in b and b['idle'] == 1000 for b in blocks)),
        ("placed at shift 2 with no fps gap", (k, gap) == (2, 0.0)),
        ("4 walk blocks used", n == 4 and g == 0.0),
        ("guest ms a frame over the walk only", abs(m['guest_ms_fr'] - want_guest) < 1e-9),
        ("main thread t86 alone", abs(m['main_t86'] - sum(100 + i for i in range(2, 6)) / fr) < 1e-9),
        ("pool A holds t150, pool B t160, t200 in neither", abs(m['poolA_t146-156'] - 1200 / fr) < 1e-9
         and abs(m['poolB_t157-162'] - 800 / fr) < 1e-9),
        ("idle ms a frame", abs(m['idle_ms_fr'] - 4000 / fr) < 1e-9),
        ("walk_s is the walk's length", m['walk_s'] == 15.0),
        ("a walk with no blocks gives None, not 0", guestcpu.walk_cpu(blocks, wins, (900.0, 910.0))[0]['guest_ms_fr'] is None),
        ("arm letter from the folder name", guestcpu.arm_of("runM19CF-07-F3") == "F" and guestcpu.arm_of("runX") == "?"),
        ("permutation p: separated 4 v 4 is 2/70", abs(guestcpu.perm([5, 6, 7, 8], [1, 2, 3, 4]) - 2 / 70) < 1e-12),
        ("permutation p: identical arms give 1", guestcpu.perm([1, 2], [1, 2]) == 1.0),
    ]
    for name, ok in checks:
        print(("ok   " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)} of {len(checks)} pass")
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
