# Phase 4, batch I1: three log-only instruments on the control, the rules (DRAFT, not frozen)

DRAFT, 1 Dec 2026. Not frozen: the kit can't make an arm that adds a line yet, and the readers for the three outputs
aren't written. Freeze after both, before any folder is made.

Phase 4's exception allows tests that only measure, as one-line changes from the control. Three instruments the primer
asks for are already in the installed alpha, print nothing until switched on, and are log-only by their own source
comments (read 1 Dec in the rebuilt alpha tree). This batch turns each on alone, to collect what they print and to
check that turning them on doesn't move the six numbers. Gaps list: `drafts/phase6-measurement-gaps.md` (lane 6F).

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), whole cache
restored before every start. 18 starts: 6 controls and 4 of each of 3 arms (C p l s | s l p C, and so on, every arm at
the same mean place). About 3.4 h; it fits beside L6 (12 starts) in one night of about 5.7 h.

## The arms (each one line added)
| arm | line added | prints | what it settles | cost, by its source |
|---|---|---|---|---|
| p | `EDEN_UP_CPU_PAIR_PROBE=1` | `EDEN_UP_CPU_PAIR_PROBE cpus=…` and one `EDEN_UP_CPU_PAIRS cpu=N rt_ns=…` per CPU, once at start, to **heap.log** (stdout) | which CPUs share a CCX (siblings tens of ns, one CCX ~100, across CCXs a few hundred), so whether placement puts the front and back on one CCX (primer ch. 08) | once at boot, tens of ms |
| l | `EDEN_UP_LISTWAIT_STATS=1` | `EDEN_UP_LISTWAIT_STATS …` every 10 s, eden_log | where the front waits for the GPU-written lists, what reads them, how the back runs out of work: the field walk's 12.5 ms front wait (primer ch. 04) | log only, plus one deferred marker around each list entry read from a copy and one fence refresh before each blocking copy wait |
| s | `EDEN_UP_GPU_PASS_TIME=1` (misnamed: no pass timing) | `nx2:vi2 last 600 presents game speed …`, the frame-time bins, and `EDEN_UP_LOAD_CENSUS …` per 10 s, eden_log | the game's own speed (in-game against wall seconds), frame times in 16.7 ms steps (a hitch measure), and what the game loads: phase 6's 6d and 6e | one flag test per present, a guest read per present, a lock per load event |

**Not here:** `EDEN_SAMPLE_THREADS=GPUBack` (needs the alpha's symbols; asked on #7) and per-pass GPU time (not in the
alpha). The game-speed reading needs the game's dynamic-fps routine, so it says "no dynamic-fps routine" when
DYNAMIC_FPS is off: it can't measure L4B's h, which stays a hold.

**Proof.** Each arm's own line must print in each of its starts, and in no other start: p's in heap.log, l's and s's
in eden_log. A start that fails either doesn't count.

## The calls
- **The cost check, per arm:** the six numbers against this batch's controls, two-sided permutation, p < 0.01 moved
  (4 against 6: the smallest p is 1/210, about 0.005, so only the clearest move can show). "Moved" means that
  instrument's readings carry the move as a caveat, and it isn't turned on in comparisons.
- **The readings** are reported, not tested: p's CPU round-trip table (and the pinned CPUs from the placement lines);
  l's per-10 s waits on the field walk; s's game speed and frame bins on the field walk and the load census at the load.
- **Hold:** fewer than 4 arm starts count. **Stop:** two crashes in an arm end that arm.
- At least 5 eligible controls, else rerun controls.

## Before freezing
1. The kit: an arm that adds lines (`ADD` beside `BATCH`'s removed lines), and its proofs (`H:` for heap.log exists
   since L7W amendment 1).
2. Three readers, each tested on a start that has the line (Vampinity's T180+ runs on GHB may carry s's lines;
   search `runs/` before assuming none do).
3. Check run993's heap.log, if it was kept: it may already hold p's table.
