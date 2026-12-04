# Batch I1: three log-only instruments, read (4 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18)
with the whole cache (ws2) restored before every start. Rules: `batch-i1-rules/BATCH-I1-RULES.md` (sha1 b850d5cfb460),
amendments 1 (arm s also times GPU passes) and 2 (the rerun) beside it. Runs: `runs/GrowingBlackBeans/2026-12-04-runM1I1-*`
(18): 6 controls and three arms of 4, each one line added to the control:
- p: `EDEN_UP_CPU_PAIR_PROBE=1`;
- l: `EDEN_UP_LISTWAIT_STATS=1`;
- s: `EDEN_UP_GPU_PASS_TIME=1`.

## In short
- **The rerun counts:** 18 of 18 ran, all met the gate, warm, none fast, no crash, no hang, 6 of 6 controls eligible.
  The first sitting (3 Dec) ran just after a console restart and 17 of 18 missed the gate, so none of it is packed
  (amendment 2). This one ran on a console up more than 2 hours.
- **Costs:** p showed no cost. l and s each moved field-walk fps, by about 0.6 and 0.7 (median differences). Their readings carry that, and
  neither goes on where fps is compared.
- **Which work fills the GPU's time on the field walk:** 30.6 ms a frame. 72% of it is render targets under 64 MiB
  (about 22 ms), 18% the game's compute, and uploads plus ASTC decode about 1.3%.
- **The front waits on the back more than on the GPU:** 37% of the front's field-walk time is spent stopped for the
  back (about 20 ms a frame), 21% blocked on the GPU (about 11.5 ms).
- **The front (CPU 6) and the back (CPU 8) are on different CCXs,** about 480 ns a round trip.
- Nothing is adopted or removed: these are instruments.

## The cost check (4 arm starts v 6 controls, two-sided permutation, moved at p < 0.01)
| Arm | Result | Moved number |
|---|---|---|
| p, the pair probe | no cost seen | none (lowest p 0.19) |
| l, list-wait stats | moved | field walk 18.05-19.08 v 18.95-19.63 fps, p 0.0095 |
| s, frame shape and pass time | moved | field walk 18.44-18.65 v 18.95-19.63 fps, p 0.0048 |

No other number moved in any arm. Proof: each arm's own line is in each of its 4 starts and in no other start.

## The readings (4 of 4 starts in every arm)
**p: the CPU map.** Identical in all four:
- CPUs 0-7 on one CCX, 8-12 on the other;
- SMT siblings 63-64 ns, the same CCX 80-100 ns, across 477-498 ns;
- the front (6) and the back (8) across, 481-482 ns.

**l: the front's field-walk time,** in ms per second:

| | working | stopped for the back | blocked on the GPU | idle |
|---|---|---|---|---|
| L1-L4 | 231-253 | 364-389 | 208-219 | 163-171 |

- "Stopped for the back" is the front draining the back's ring (`GpuSplit::DrainAt`, `WaitFor` in the T186 source):
  about 7,700 waits a second, or roughly 415 a frame.
- Blocked on the GPU, about 11.5 ms a frame, close to the 12.5 ms found on T186 on 15 Nov.

**s: GPU time by kind** (`EDEN_GPU_PASS_BUCKET`). Field walk, with after the black in brackets. Both are the scorer's own
windows: the field walk from 8 s after the route's line 46 to line 92, and after the black from 70 s after the load's
low point to the end.
- total 30.1-30.8 ms a frame (42.3-42.8); busy 56-59% of wall time;
- render targets under 64 MiB 72-73% (79%);
- the game's compute 18% (14%);
- copies and blits 4.5% (3%);
- buffer uploads about 1% (0.7%);
- ASTC decode 0.3% (0.8%).

The two large depth targets (4096² D32 of 64 MiB, 12288² D16 of 288 MiB) record 0.0 ms. The busy share
agrees with `EDEN_GPU_TIME`'s 55-58%.

**Corrected 4 Dec evening:** this paragraph first said the earlier "38-41 ms a frame on the field walk" came from
`EDEN_GPU_TIME` overcounting at lower fps. That was wrong. 38-41 ms is the **after-the-black** figure, carried under
the field walk's name.
- A read of 466 alpha field-route runs with eglog (its `EDEN_GPU_TIME` placement fixed the same day) gives the walk
  30.1 ms a frame, the same as this probe's 30.1-30.8.
- After the black the two timers agree: 42.3-42.8 ms a frame by this probe on the scorer's window, the same as
  `EDEN_GPU_TIME`. *(Corrected again after review: an earlier version gave 35.3-35.5 here and called the timers
  different. That figure came from the probe reader's own window, which starts at the gate and so includes the load.
  It wasn't the GPU's time after the black.)*

**s: frame shape, game speed, loads:**
- Game speed: 0.73-0.86 on the walk, about 0.70 after the black.
- Frame shape: the walk's largest bin is 33-50 ms; after the black most frames take 50-67 ms.
- Load census after the black: about 12,000 storage reads (5.6-5.8 GiB, about 8,700-9,100 of them seen again) and about
  2,240 zstd decodes (430 MiB).

## Against what we expected (written before start 1)
- p: "CPUs 0-7 on one CCX and 8-12 on the other, so the front and back across CCXs. Quiet on cost." Both as expected.
- l: "the front blocked on the chip about 12.5 ms a frame. Quiet on cost, or a small fps move." About 11.5 ms. A small
  fps move. Not expected: the wait for the back is the larger share.
- s: "game speed under 1.0 on the walk; most frames in the 50-83 ms bins. Quiet on cost." Under 1.0, yes. Frames
  mostly 33-50 ms on the walk. A small fps move.

## What this can and can't see
It speaks for the gate load on this route, handheld, from a warm start. The pair probe reads one moment at boot. The pass
buckets lump every target under 64 MiB together, so which small target holds the 22 ms isn't visible here.
