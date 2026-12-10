# Phase 4, batch B: rules DRAFT (22 Nov, evening). Not frozen. No folders. Don't run from this.

Freeze as BATCH-B-RULES.md after batch A is read and the user agrees the open choice below. Same build, route, restore,
order, eligibility, six numbers, calls and stop as BATCH-A-RULES.md.

## The arms
| arm | removed | what really changes (read in T186's source) |
|---|---|---|
| x, reserve floor | GUEST_RESERVE_FLOOR | floor 32 -> 128 blocks, = the target. So while the pool is short: nothing is spared to writes above the floor (guest_memory_service.inc:359), the keeper refills to 256 MiB instead of 64 (:3363), the caches see the higher target and call memory short below 128 MiB held instead of 32 (:2181, performance.h ViewOfPool). Reserve lend and buffer lend have nothing to give. JIT lend under floor still lends, down to 16 blocks |
| y, reserved tables | UP_RESERVE_TABLES | six texture tables and the buffer table (15.2 MiB) grow by doubling. Can ask about 10 MiB at the worst moment |
| z, DMA scratch | UP_DMA_SCRATCH_MIB | four engines' read and write scratch, 11 MiB each = 88 MiB in all (not 22), grow to the largest copy instead |

x is reported as "reserve floor out: shedding off, with the caches' short-memory signal". JIT reserve lend is screened with it.

## Proof
| arm | the right env ran | it acted | best quiet verdict |
|---|---|---|---|
| x | `EDEN_UP_JIT_LEND_UNDER_FLOOR mode 2: ... (floor 32)` in controls, `(floor 128)` in the arm. Controls: 18 of 18 have 32, none 128 | reserve block count at or under 32, reported against the controls. Not required absent: the reserve can drain that far with the floor out too | no change seen only if that count separates; else no harm seen |
| y | `EDEN_UP_RESERVE_TABLES (texture cache: images|buffer cache: buffers)`: 2 lines in 18 of 18 | no count line (growth prints nothing). Report `EDEN_UP_TABLE_REFUSED` (0 in 18) | no harm seen |
| z | `EDEN_UP_DMA_SCRATCH_MIB: (read and write scratch hold|no memory to reserve)`: 4 lines in 18 of 18 | the reserve itself is the act. Report stripes, backstop and the census live heap | no change seen |

## Expected, written before any start (inferred, not measured)
- x: harm after the black (more refusals, more seconds under 16 MiB); crash risk higher.
- y: medians flat; a small risk of a long frame, a missing image or a crash when the table grows at the bottom.
- z: 50-88 MiB less live heap; the black +0 to +60 MiB, under what this batch can see; a longer worst frame possible.

## The open choice
y. The independent review says drop or postpone it: 4 starts miss the risky growth about 1 time in 5, and can only show
harm. Recommended here: keep it, as agreed with Vampinity, capped at "no harm seen".

## Kit changes before freezing (not during batch A)
- x's env check = the floor line above. Today's rule (up to 4 lines at or under 32 blocks in the arm) can call a correct
  arm start "wrong settings".
- y capped at "no harm seen"; report table refusals, and z's extra counts.
- The folders' headers carry x's full scope and z's 88 MiB.

## Overlap search
SWITCHES.md and the 19 Nov ledger: none of the three was ever tested on and off apart (on in about 1,810, 530 and 500
runs). Floor: three T130/T132 findings name it, none an on/off test. Nothing in our docs. Forks by branch name only.
