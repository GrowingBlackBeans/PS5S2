# Batch 9B: every same-store quiet line off together (n), and TRUST_COPY alone (t), read (4 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18). The whole
cache restored from ws2 before every start. Rules: `batch-9b-rules/BATCH-9B-RULES.md` (sha1 1a66dcba746a), amendment 1
beside it (sha1 83ce475c70ae: the balanced order `C n t C C t n C C t n C C n t C`). Runs:
`runs/GrowingBlackBeans/2026-12-04-runM19B-*` (16), one sitting of 189 min. Read with our batch kit, as every phase 4
batch.

## In short
- **16 of 16 ran.** Every start booted the warm store (80,770 known, 3 own records, Total Pipeline Count 4) with the
  driver cache loaded, ran the settings as written, and completed. No crash, no hang, none in the fast state.
  **8 of 8 controls eligible** (the rules need 7).
- **n: quiet.** "Removed together, no change seen (handheld, field, warm)." No number reached p < 0.01. The 38
  same-store lines phase 4 called quiet are quiet together on this route too. By the frozen call, **lane 4's five open
  mix moves (L4 q, L4 s, L4B d, e, g) were not pairs of quiet units**: they were false moves, or pairs that need a moved
  unit, which stays on here. This batch can't tell those two apart.
- **t: quiet.** "Removed, no harm seen", the best verdict t can reach. No crash, no `bad_alloc` on the GPU thread.
- **Named, not a move:** n's field walk ran a little slower (median 18.73 fps against 19.09; three of four n starts
  below the slowest control), p 0.063. Above the bar, and in the direction the rules didn't expect for n.
- **But n is not quiet everywhere: after the black it carries `MEMORY_REPORT_THREAD`'s cost.** In all four n
  starts, every 5 s window after the black has one frame of 207-250 ms (controls: 88-105 ms), and play there runs
  13.4-13.6 fps against the controls' 13.7-14.2. The six numbers can't see it (below). Batch C's z (that line alone)
  shows the same thing, and C's read called it "no harm seen": **a correction to C's read**
  (`batch-c-memory-2026-11-25.md`, note at its top). The other 37 lines add
  nothing to it.
- **Nothing changes in the play settings.** As the rules say, a quiet result is no reason to switch a line off; the
  play settings change only through Vampinity.

## Proof that each arm took
- **n:** none of the 38 lines is echoed in any n start's heap.log, and all 38 are in every control. Its own lines are
  absent in every n start and present in every control: the list-write line (1 in each control), the every-1,024 line
  (1), play builds freed (6), wide affinity's thread lines (13).
- **t:** heap.log's `EDEN_ENV EDEN_GBB_TRUST_COPY=1` echo is in all 8 controls and in none of the 4 t starts (checked by
  hand as well). The kit prints "absent in the arm NO" for t: that is its cap for a unit that prints nothing else
  (`CAP[('9B','t')] = 'no harm'`), which holds the verdict at "no harm seen". It is not a failed proof.

## The six numbers (each arm, 4 starts, against 8 eligible controls; two-sided permutation, moved at p < 0.01)
| Number | n (4) | t (4) | Controls (8) | p (n) | p (t) |
|---|---|---|---|---|---|
| graphics refusals to script_end | 0-13 (median 3.5) | 0-5 (1) | 1-12 (5.5) | 0.75 | 0.081 |
| largest block at the black, MiB | 1,109-1,396 (1,200) | 1,167-1,339 (1,234) | 1,032-1,326 (1,171) | 0.51 | 0.29 |
| seconds under 16 MiB | 18-30 (23) | 14-30 (20) | 6-32 (17) | 0.32 | 0.60 |
| worst frame after the black, ms | 1,377-3,651 (2,058) | 1,198-2,218 (1,202) | 1,229-2,845 (1,437) | 0.23 | 0.55 |
| load, s | 12.2-26.8 (22.7) | 9.6-23.2 (19.2) | 11.6-23.6 (19.8) | 0.33 | 0.91 |
| field walk, fps | 18.35-19.21 (18.73) | 18.99-19.50 (19.17) | 18.88-19.55 (19.09) | 0.063 | 0.64 |

Distinct failed image shapes, beside the tries: n 0-2 against 0-7 (p 0.43); t 0-1 against 0-7 (p 0.30).
GPU `bad_alloc` caught: 0 in every start.

## Per start
| Start | Arm | Refusals | At the black, MiB | s < 16 MiB | Worst after the black, ms | Load, s | Walk, fps |
|---|---|---|---|---|---|---|---|
| 01 C1 | C | 6 | 1,326 | 18 | 1,486.7 | 19.8 | 19.55 |
| 02 N1 | n | 1 | 1,396 | 18 | 1,377.0 | 12.2 | 18.68 |
| 03 T1 | t | 1 | 1,242 | 14 | 1,198.1 | 9.6 | 18.99 |
| 04 C2 | C | 2 | 1,152 | 20 | 1,243.6 | 19.8 | 19.49 |
| 05 C3 | C | 10 | 1,239 | 14 | 2,845.3 | 20.0 | 19.04 |
| 06 T2 | t | 0 | 1,167 | 16 | 1,199.0 | 19.9 | 19.19 |
| 07 N2 | n | 6 | 1,109 | 30 | 2,672.8 | 25.2 | 18.78 |
| 08 C4 | C | 3 | 1,032 | 16 | 1,387.4 | 18.1 | 19.19 |
| 09 C5 | C | 1 | 1,056 | 26 | 1,266.9 | 11.7 | 18.88 |
| 10 T3 | t | 5 | 1,339 | 30 | 2,218.0 | 23.2 | 19.14 |
| 11 N3 | n | 13 | 1,141 | 28 | 3,651.3 | 26.8 | 18.35 |
| 12 C6 | C | 5 | 1,145 | 6 | 1,229.1 | 11.6 | 18.91 |
| 13 C7 | C | 10 | 1,289 | 14 | 2,100.9 | 20.3 | 18.93 |
| 14 N4 | n | 0 | 1,259 | 18 | 1,442.2 | 20.1 | 19.21 |
| 15 T4 | t | 1 | 1,225 | 24 | 1,204.8 | 18.4 | 19.50 |
| 16 C8 | C | 12 | 1,190 | 32 | 1,744.5 | 23.6 | 19.13 |

## Outside the six numbers: a stall in every window after the black
Our evaluation snapshot (`tools/GrowingBlackBeans/evaluation`, #67) reads every 5 s window of every run by place. After the black, n differs
from the controls in every start, with no overlap:

| After the black (median per start) | n (4) | t (4) | Controls (8) |
|---|---|---|---|
| worst frame of a 5 s window, ms | 214-218 | 94-96 | 93-98 |
| fps | 13.4-13.6 | 13.8-14.1 | 13.7-14.2 |
| back busy, ms a frame | 38.8-40.2 | 37.1-37.8 | 36.4-37.6 |
| windows with a hitch (#66's rule) | all | 0-2% | 0-2% |

- **When:** from the first window of play after the load to the end of the script, about one 210-250 ms frame in
  every window. The field walk before the black doesn't show it.
- **Why the six miss it:** "worst after the black" is the run's single worst frame, which the load itself sets
  (1.2-3.7 s), and field-walk fps is read before the black. A stall that repeats once a window after the load, and
  costs about half a frame a second, falls between them.
- **Which line:** `MEMORY_REPORT_THREAD`. Every single-arm batch's after-the-black windows were checked in the snapshot:
  only batch C's z (`MEMORY_REPORT_THREAD` out alone, 4 starts) shows it, at 216-220 ms a window and 13.5 fps. n
  matches it, so the other 37 lines add nothing. C's rules give the mechanism: with the line out, "the low-memory burst
  report and the heap trim run on the GPU thread again". After the black, memory is at the wall, so the report fires
  every window and holds the GPU thread about 120 ms; before the black there's room and it doesn't fire (inferred from
  the rules' text and the timing, not traced in the source).
- **Not a call under the frozen rules,** which are the six numbers. By them n is quiet and stays quiet. What it
  changes is the substance: **37 of the 38 are quiet together; `MEMORY_REPORT_THREAD` is not quiet,** and C's
  "no harm seen" for z is corrected. It's on in the control and in the play settings, so nothing breaks.
- **For the next batch rules:** add a seventh number, the median worst frame of the windows after the black (or their
  fps), so a stall that repeats every window can't hide behind the load's one long frame.

## Against the expectations written before start 1
- **n, "most likely quiet":** it was. The memory lines the rules thought likeliest to show together at the black (the
  holds, the reserve floor, the gate, the reserved tables) moved nothing there: the block at the black, the time under
  16 MiB and the refusals all sit inside the controls' range. No crash at the load.
- **n's field walk:** the one number that leaned is the walk, slightly slower, not a memory number at the black. Among
  the 38, the ones that can act during play include the four JIT lines, `UP_OOT_POLL_BACKOFF`, `UP_OOT_FAST_LOOKUP` and
  wide affinity (inferred from their names and batches, not measured here). With p 0.063
  this is a lean, not a call; the rules give no split for a quiet arm.
- **t, "quiet; if anything, the walk slightly lower":** quiet, and its walk is the controls' (p 0.64). No issue-21 crash
  without frame-ahead, as expected. Its refusals lean lower (median 1 against 5.5, p 0.081): not a move.

## Against the corpus (the evaluation's first delta)
The controls look like every other warm alpha control batch. On the scorer's numbers, across 1,248 warm alpha
field-route runs in snapshot 2026-12-04-4: walk median 19.07 fps (quartiles 18.87-19.31), load 21.1 s (19.0-24.2), worst
after the black 1,761 ms (1,267-3,160). 9B's controls: 19.09 fps, 19.8 s, 1,437 ms. 16 starts, none crashed: in line
with "stock settings don't crash on the field route".

## What this can and can't see
The gate load on this route, handheld, from a warm start, through the field walk. Not long play (memory wears down
there), docked play, another firmware, or the picture. With two arms, about one batch in fifteen shows a false move on
one of the six numbers; this one showed none.
