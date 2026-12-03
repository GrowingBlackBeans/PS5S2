# Batch L6: lane 6c's kernel resource cap out alone, read (3 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18)
with the whole cache restored before every start. Rules: `batch-l6-rules/BATCH-L6-RULES.md` (sha1 82e1f633cf5d),
frozen 27 Nov 05:05 UTC, before start 1. Runs: `runs/GrowingBlackBeans/2026-12-03-runM1L6-*` (12): 8 controls and 4
starts of the arm (`EDEN_KERNEL_RESOURCE_MIB=8` taken out), in one sitting, C w C C w C C w C C w C.

## In short
- 12 of 12 ran, all restored and warm, 0 in the fast state, no crash, no hang. **8 of 8 controls counted.**
- **The cap was quiet: "removed, no harm seen (handheld, field)".** No number came near the bar (p < 0.01); the lowest
  p was 0.27 (the largest block at the black).
- **The route never put the cap to work.** No start, control or arm, printed a `pages are in use` line or an
  `of 8 MiB` line: the game didn't reach the resource inside the ~465 s route, as the rules expected. So "not
  exercised" describes it as well as "no harm seen". Whether 8 MiB is ever too little can only show in long play.
- Nothing is adopted or removed: phase 4 explains the control.

## Proof the arm took
The line prints nothing on this route, so the proof is the env the app read: heap.log's echo
`EDEN_ENV EDEN_KERNEL_RESOURCE_MIB=8` is in 8 of 8 controls and in 0 of 4 arm starts. The kit's settings check agrees
for every start.

## The six numbers (4 arm starts v 8 controls, two-sided permutation, moved at p < 0.01)
| Number | Arm (4) | Controls (8) | p |
|---|---|---|---|
| graphics refusals to script_end | 2-13 (median 4) | 1-20 (median 8) | 0.34 |
| largest block at the black, MiB | 1,021-1,262 (median 1,104) | 994-1,321 (median 1,238) | 0.27 |
| seconds under 16 MiB | 20-40 | 10-70 | 0.93 |
| worst frame after the black, ms | 1,249-4,888 | 1,189-5,510 | 0.93 |
| load, s | 12.0-22.9 | 7.7-28.2 | 0.84 |
| field walk, fps | 18.99-19.56 | 18.86-19.57 | 0.73 |

Distinct failed image shapes, beside the tries: 0-3 v 0-6 (p 0.37).

## Reported, not tested
- **The census at the black** (the last `EDEN_MEM_CENSUS_POOL` before the gate's `wait_met line=92`): the heap reads
  1,167-1,263 MiB in the arm against 1,152-1,216 in the controls; two arm starts (W3 1,263, W4 1,231) are above every
  control. That is the direction and about the size the rules expected (about 39 MiB held from boot), but the census
  prints only on triggers and can be up to ~100 s stale, so it's a hint, not a result. `out` splits into two groups
  (about 9,250 and 10,650 MiB) in both arms, which is census timing, not the arm.
- **The cap running out** (`EDEN_KERNEL_RESOURCE all ... pages are in use`): 0 in all 12. **`of 8 MiB` lines:** 0 in all 12.

## Against what we expected (written before start 1)
- "About 39 MiB less room in the arm, from boot … below what 4 against 8 can see at the black. So most likely quiet."
  Quiet, as expected. The arm's median at the black is 134 MiB lower, inside the controls' 327 MiB spread.
- "No `pages are in use` line in any start." None.

## What this can and can't see
It speaks for the gate load on this route, handheld, from a warm start, through the field walk. It can't see long play,
where the game first uses the resource (at 98-1,191 s in earlier logs, never more than 1 MiB of 8 so far), docked play,
another firmware, or the picture. A quiet line here is no reason to remove it from the play settings.
