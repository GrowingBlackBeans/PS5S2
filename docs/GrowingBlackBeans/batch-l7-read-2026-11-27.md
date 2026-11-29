# Batch L7, the read (lane 7's re-opened lines; read 29 Nov 2026, desk)

Rules BATCH-L7-RULES.md (sha1 f79d40a9ebd4, frozen 25 Nov before start 1) with amendment 1 (sha1 2e82c4f1c87f, z's
proof line) and amendment 2 (sha1 642c95d1b7d7: fast-state starts don't count; a control cut at the close counts),
all in docs/GrowingBlackBeans/batch-l7-rules/. The 28 starts are in runs/GrowingBlackBeans/2026-11-27-runM1L7-*.

**28 of 28 counted**, every one restored, warm, with the settings written for it, and completed; 0 in the fast
state; no crash, no freeze. **12 eligible controls** (10 needed). They came from four sittings on the runner: the
first (4 starts), a rerun of C2 and C6 (2), the normal starts of the redo (8), and the redo's 14 fast-state starts
run again on the night of 27 Nov (14, all normal: 135-140k ring words a frame, 16.8-18.4 fps in the field). The void
second sitting (wrong env) and the fast-state starts are not counted and not packed. Each run's NOTE.md names its
sitting.

## With and without the cut-close exception (Vampinity's ask on PR #51)
The read was run twice, once as frozen and once with the exception switched off for L7. The two outputs are
**identical**: none of the 12 counted controls was cut at the close, so amendment 2's point 6 decides nothing here.

## The calls
| arm | taken out | call | the number that moved | arm | controls | p |
|---|---|---|---|---|---|---|
| w | the JIT set (JIT_TABLE, FCMP_ADC, CHECKBIT_FLAGS, FREE_MOVES, R13, PAGE_REUSE) | **moved** | field walk fps | 18.14, 18.12, 18.06, 17.73 (median 18.09) | 18.57-19.61 (median 19.17) | 0.0005 |
| x | preload all pipelines | quiet: removed, no harm seen; no change at the boot | - | | | |
| y | code-memory reserve 256 (target back to 256 blocks) | **moved** | free block at the black, MiB | 968, 937, 1067, 1042 (median 1005) | 1023-1292 (median 1204) | 0.0038 |
| z | IR free at boot builds | quiet: removed, no harm seen | - | | | |

- **Both moves are the ones written before any start.** w: "field-walk fps down about 1-2" (seen about -1.1).
  y: "256 MiB more held by the reserve: less room at the black" (seen about -200 MiB at the median). y's own line
  (`reserve N blocks (floor 32, target 128)`) is in all 12 controls and in none of the 4 y starts, so the arm took.
- Nothing else moved in any arm: refusals, seconds under 16 MiB (y: p 0.17), worst frame after the black, load
  seconds. Distinct failed image shapes are reported beside the refusals: 0-8 in the arms against 0-7.
- x: every x start booted Total Pipeline Count 4 and left 0 pipelines for first use. z: the 6 "IR freed" lines are
  IR_FREE_RUNTIME's, on in every arm (amendment 1), so z has no line of its own.
- The rules' own caution: identical controls give a false move in about 3-4% of arms, about one batch in seven.

## Per start, controls
Field walk fps: C1 18.57, C2 19.16, C3 19.32, C4 18.71, C5 19.18, C6 19.06, C7 19.61, C8 19.49, C9 19.43,
C10 18.94, C11 19.52, C12 18.82. Free block at the black (MiB): C1 1209, C2 1205, C3 1275, C4 1292, C5 1112, C6 1023,
C7 1262, C8 1038, C9 1203, C10 1149, C11 1271, C12 1151.

## What follows by the rules
- **w is split** into its six lines, as AS split A's drain: a new batch, its rules frozen before its first start.
- y's move is the reserve doing what its line says; it isn't a fault. Phase 4 explains the control: nothing is
  adopted or removed. It speaks for the gate load on this route, handheld, from a fresh start; not for long play,
  docked, another firmware, or the picture (the JIT set's old flashes need captures).
