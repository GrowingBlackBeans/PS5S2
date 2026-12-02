# Phase 4, batch L7W: the JIT set split into its six lines, the rules

FROZEN: 2026-12-01 14:10 UTC (1 Dec, morning local), before start 1 and before any folder was made. Don't edit:
the hash is in every header.

L7 (`BATCH-L7-RULES.md`, read in PR #52) took the JIT set out as one arm, w, because its old verdict was for the set,
and said it is split only if it moves. It moved: the field walk was about 1.1 fps slower without it (18.09 v 19.17).
This batch takes each of its six lines out alone, to say which carry the move.

**`EDEN_UP_SHADER_REMOVAL_REFRESH` is not in this batch,** although L4S's rules sent it here. Its action prints a line
the first time and at every doubling (`EDEN_UP_SHADER_REMOVAL_REFRESH: stages looked up again after a removal that
freed programs`, `video_core/shader_cache.cpp`), and that line appears in **none of 101 field-route controls** (M1 to
L4B, read 1 Dec) **nor in runPlay6's hour of play.** With no removal to refresh after, the unit takes the same early
return on or off, so taking it out can't change anything on this route: "no change possible on this route, no start
needed", like lane 6's lines. Its two mix moves (L4 r, L4B g) go to partners, as L4S's read will credit them.

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), the whole
cache restored before every start (the runner's `--warm-copy`). The control is the control env as it is. 36 starts:
12 controls and 4 of each of 6 arms, in four rounds whose arm order runs forward, back, forward, back, so every arm has
the same mean place (C a b C d e C f g | C g f C e d C b a, twice). No more than two arm starts come in a row. One run
on the runner, `--warm-copy`; batch B's amendments 2 and 3 apply. About 7 h at L4B's 11.3 minutes a start.

## The arms (each one line, taken out alone)
| arm | line taken out | what is really off (alpha source) |
|---|---|---|
| a | JIT_TABLE | the JIT's direct page table (`headless/jit-page-table.cmake`): loads and stores decode the packed entry again. **Page reuse needs the direct table, so a also stops page reuse acting:** a is table + reuse, g is reuse alone |
| b | JIT_FCMP_ADC | the compare-and-carry code path for float compares |
| d | JIT_CHECKBIT_FLAGS | the cheaper flag code for check-bit instructions |
| e | JIT_FREE_MOVES | the register allocator's free moves |
| f | JIT_R13 | r13 stays out of the allocator's registers |
| g | JIT_PAGE_REUSE | nearby accesses no longer share one page lookup (`headless/dynarmic/page-reuse.cmake`) |

The five code-generation lines are read in `headless/main.cpp`: each line of its own wins, and `EDEN_JIT_CODEGEN` (not
in the control) would turn all of them on. Unset means off, so an arm's env just lacks its line.

**Proof.** The boot prints `EDEN_JIT_CODEGEN free_moves=… r13=… fcmp_adc=… checkbit_flags=… page_reuse=…` and
`EDEN_JIT_TABLE direct=…`, but to stdout, which our logs don't keep. No arm prints a line of its own that the kit reads,
so the runner import's env check is the proof for all six (the line absent in the arm's env, present in every other
start's), and each arm's best quiet verdict is "removed, no harm seen".

## What counts
As L4S, unchanged:
- A start, a control (including L7 amendment 2's cut at the close), the state rule (median ring k words a frame over
  90-140 s under 110k is FAST, doesn't count, and is rerun at the end; the runner stops at the first one), and the
  reruns.
- Read against this batch's eligible controls only. **Fewer than 10: rerun controls, or the batch is called short.**
- A hang stops the runner; the rest is planned from the next number. A hang in an arm is a result for that arm
  ("moved: harm the controls don't show") and isn't rerun.
- A start whose script stops before the field walk ends doesn't count for the six numbers. If it happens in all four
  of an arm's starts and in no control, the arm is "moved: the route can't be driven".
- **If the night ends early:** after start 18 every arm has 2 starts and there are 6 controls. The rest runs the next
  night in the same order, and the read waits for all 36.

## Numbers
As L4S: survival read apart; six tested (graphics refusals to script_end, largest block at the black, seconds under
16 MiB, worst frame after the black, load length, field-walk fps; scorer 10); distinct failed image shapes beside the
tries. A number missing in any start of an arm isn't tested for that arm, and the read says so.

## The calls
- **Moved:** a crash in an arm when no warm control crashed, or a two-sided permutation p < 0.01 on any of the six.
  With 4 against 12 the smallest two-sided p is 1/1820, about 0.0005.
- **Moved alone:** the line carries that part of the set's move; the read gives its size (arm median against control
  median). If a and g both move on fps, a's size includes reuse's, and the read says how much of a is left after g.
- **Quiet alone:** "removed, no harm seen".
- **None moves, or the sizes add to well under the set's 1.1 fps:** the set's move is spread across lines, each under
  what 4 against 12 sees. The read says so and gives the set's verdict as L7's; nothing is rerun to chase it.
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes don't.
- **Hold:** fewer than 4 arm starts count and it isn't moved. **Stop:** two crashes in an arm end that arm.

## Expected, written before any start (inferred, not measured)
- a: the largest single move, field walk down perhaps 0.5-1 fps (every guest load and store takes the longer decode),
  and maybe a little more room at the black (the direct table's mirror isn't committed; the pool's `tables` holder is
  about 170 MiB at the black).
- g: a small fps move, under a's.
- b, d, e, f: each small; likely quiet one by one at 4 against 12.

## What this can and can't see
Identical controls give a false move in about 3-4% of arms, so with six arms about one batch in five shows one.
Vampinity's earlier verdicts on these lines were on other builds (T61, T101) and about flashes: at the pond the set
went with full-scene dark flashes, and the table alone had the most (SWITCHES.md). **This batch can't see flashes:** it
speaks for the gate load on this route, handheld, from a fresh start, not for the picture, long play, docked or another
firmware. Nothing is adopted or removed: phase 4 explains the control.
