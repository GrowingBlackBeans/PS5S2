# Batch L7W: the JIT set split into its six lines, read (night of 1-2 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18)
with the whole cache restored before every start. Rules: `batch-l7w-rules/BATCH-L7W-RULES.md` (sha1 01f5e7c8dbf5),
frozen 1 Dec 14:10 UTC, before start 1. Runs: `runs/GrowingBlackBeans/2026-12-01-runM1L7W-*` (36). The set these
lines come from moved as one arm, w, in L7 (`batch-l7-read-2026-11-27.md`): field walk 18.09 v 19.17 fps.

## In short
- 36 of 36 ran, all restored and warm, 0 in the fast state, no crash, no hang.
- **11 of 12 controls counted.** C3 (start 7) missed the gate: the last push over the bridge didn't reach it, the
  WAIT at line 92 timed out at 175 s, and the load never began. The game was still running and the script was its
  own. By the rules a start whose field walk doesn't end doesn't count for the six numbers. 11 is above the floor of 10,
  so nothing was rerun.
- **a, JIT_TABLE (the direct page table), carries the set's move:** field walk 18.01-18.31 v 18.67-19.43 fps
  (p 0.0007), median 18.10 v 19.09, about 1.0 of the set's 1.1 fps. All four arm starts were below every control.
- **e, JIT_FREE_MOVES, moved on refusals only:** graphics refusals 9-29 v 2-13 (p 0.0066). The distinct failed
  shapes didn't move (p 0.080), so by the rules this is "retries moved", not "memory moved".
- **b, d, f, g were quiet alone.**
- Nothing is adopted or removed: phase 4 explains the control.

## Per line (each alone: 4 starts v 11 controls, two-sided permutation, moved at p < 0.01)
With 11 controls the smallest two-sided p is 1/1365, about 0.0007 (the rules give 1/1820, for 12).

| Line | Call | What moved, or the nearest number (arm v controls) |
|---|---|---|
| a JIT_TABLE | **moved** | field walk 18.01-18.31 v 18.67-19.43 fps (p 0.0007) |
| b JIT_FCMP_ADC | quiet | all p > 0.2 |
| d JIT_CHECKBIT_FLAGS | quiet | under the bar: field walk 18.52-18.91 fps (p 0.038), load 10.5-26.1 s (p 0.060) |
| e JIT_FREE_MOVES | **moved: retries** | refusals 9-29 v 2-13 (p 0.0066); under the bar: load (p 0.062), worst after the black (p 0.065), shapes 3-6 v 0-6 (p 0.080) |
| f JIT_R13 | quiet | all p > 0.2 |
| g JIT_PAGE_REUSE | quiet | under the bar: load 10.9-21.4 s (p 0.053), field walk 18.58-19.17 fps (p 0.093) |

## a and g
Page reuse needs the direct table, so taking out a also stops reuse acting: a is the table plus reuse, g is reuse
alone. g didn't move (median 18.76 v 19.09, p 0.093), so the rules' split of a's size doesn't apply. The most that
can be said is that reuse's own share, if it has one, is under what 4 v 11 sees. If g's median gap (0.33 fps) is
its real share, the table alone is about 0.7 of a's 1.0. This batch can't pin that down.

## Short loads
Four arm starts loaded in 10.5-12.5 s (d1, d3, g2, f4), against a control low of 18.6 s. They're spread over three
arms and none reaches the bar. L4S had a control at 11.4 s, so the route can give a short load in any arm. They're
reported, not called.

## What this can and can't see
Identical controls give a false move on one of the six numbers in about 3-4% of arms, so with six arms about one batch
in five shows one. e's refusal move is the kind most exposed to that. The batch can't see flashes, which
Vampinity's earlier verdicts on these lines were about (T61, T101, SWITCHES.md). It speaks for the gate load on this
route, handheld, from a warm start.
