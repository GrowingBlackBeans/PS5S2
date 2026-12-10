# Phase 4, batch 9C: the 25 memory lines quiet handheld, off together, docked: the rules (8 Dec 2026)

FROZEN: 2026-12-08 18:24 UTC (8 Dec), on the user's OK, before any folder or start. Don't edit: the hash is in every header. The draft before is `BATCH-9C-RULES.draft.md`; the arm is `q` in the kit and the folders. The design is
`sessions/2026-12-07/findings/9C-DESIGN.md` (step 2), and its base was decided by D0's read (`automation/batch-9c/read-D0.txt`,
DELTAS 8 Dec).

**This is a test, not a removal.** A quiet result lets phase 4 call each of the 25 "quiet docked (9c)" as well as
handheld. It is no reason to switch a line off in any play settings: those change only through Vampinity.

## Why
Phase 4 called 25 memory lines quiet **handheld** (9B: quiet with the other 13 off together; each also quiet alone or in
its lane). On the field route the handheld control has room; docked it has far less. D0 (8 docked controls, 8 Dec)
measured how much less, against L5's 16 handheld controls (medians):
- refusals 55.5 against 4.5;
- 172 s under 16 MiB against 28;
- the worst frame after the black 7.1 s against 2.0;
- the load 52.7 s against 20.3.

A line that is quiet with room to spare may be what keeps a docked start alive. **Before any of the 25 is called
removable: does taking them out change anything docked?**

**D0 decides the base:** 8 of 8 docked controls completed, and ws2 was reused with 0 left in all 8. So by the design's
rule the base is **the control env**, unchanged (not the control plus the pair), on ws2 as it is.

**The setting:** alpha T186 (01.219.028) as installed, base PS5, 13.60, the app's menu set to **docked, 1x**, the warm
field route (c4fada64155f), the whole cache restored from ws2 before every start (`--warm-copy`). 16 starts in one
sitting on the runner, 8 controls and 8 of arm Q, in this order:

`C Q Q C Q C C Q Q C C Q C Q Q C`

Mean places: C 8.5, Q 8.5. It starts and ends on a control, never more than two arm starts in a row, and each half holds
4 of each. About 3.5-4 h (D0: 95 min for 8). Batch B's amendments 2 and 3 apply; a control cut at the close counts
(`CUT_CLOSE_OK`).

## The arm
**Q: the 25 memory lines off together**, each unset so it takes its own default. Values in the control are in brackets.

| Family | Lines |
|---|---|
| Load and heap holds | `UP_LOAD_HOLD` (8000), `UP_LOAD_HOLD_FREE_MIB` (2200/512), `UP_HEAP_HOLD_AT_LOAD` (20), `UP_HEAP_HOLD_REFILL_MIB` (96), `UP_HEAP_HOLD_SPARE_MIB` (64) |
| Reserves | `GUEST_RESERVE_FLOOR` (32), `UP_RESERVE_TABLES` (1), `UP_DMA_SCRATCH_MIB` (11) |
| Heap | `AREA_CHANGE_SCRATCH_RELEASE` (1), `HEAP_KEEP_ARENAS` (1) |
| Pipelines | `NX2_PRELOAD_ALL_PIPELINES` (1), `UP_IR_FREE` (1), `UP_IR_FREE_RUNTIME` (1), `PIPELINE_MEMORY_GATE_MIB` (1024), `_MS` (2000), `_WORKERS` (1), `UP_KEEP_BOOT_PIPELINES` (1), `UP_KEEP_BOOT_PIPELINES_FLOOR_MIB` (256), `MESA_SHADER_CACHE_MAX_SIZE` (8G) |
| Texture cache | `UP_TC_SHORT_COLLECT` (1024), `UP_TC_OOM_SPARE_FRAMES` (60), `UP_AREA_BUDGET` (1) |
| JIT | `JIT_PAGE_REUSE` (1), `JIT_CACHE_MIB` (256,192,192) |
| Kernel | `KERNEL_RESOURCE_MIB` (8) |

All 25 are in 9B's n and in the control env (checked 8 Dec).

**None renames the shader store.** `PRELOAD_ALL_PIPELINES` is on the alpha's store list, but the source-stamp mode
(on in the control) leaves it out of the name, as in 9B. So every start boots the warm store.

**What comes off with them** (as 9B's): with the reserve floor out, `JIT_RESERVE_LEND` can lend nothing; with load hold
out, its drain step goes too, while pressure drain stays on.

**Not in Q:** 9B's other 13 lines.
- **The report thread:** not quiet (RT, #88).
- **The 12 that aren't memory:** JIT code shape (`JIT_FCMP_ADC`, `JIT_CHECKBIT_FLAGS`, `JIT_R13`), the disk cache
  (`RADV_PS5_DISK_CACHE_PUT_NEW`, `_ZLIB_LEVEL`, `UP_DRIVER_CACHE_EVERY`, `UP_FIRST_START_LIST_WRITE`), threads
  (`UP_FRITCHII_WIDEAFF`), lookups (`UP_OOT_FAST_LOOKUP`, `UP_OOT_POLL_BACKOFF`, `NX2_RADV_MESH_COMPUTE_LATE_DEREFS`),
  and the transcode wait (`NX2_TRANSCODE_WAIT`).

## What counts
**A start:**
- the warm boot: 80,770 known, 3 own records, Total Pipeline Count 4;
- **a docked boot:** stderr's `launch: Console mode: Docked`. A start without it is void and rerun at the end, and the
  sitting stops at the first one: the menu was not set;
- the env that ran is checked against the folder's (the kit's settings check, from heap.log's echo).

**Proof that Q took:** none of the 25 is echoed in a Q start's heap.log, and all 25 in every control. The pipeline gate's
line (`EDEN_PIPELINE_MEMORY_GATE: builds take turns under`) is in every control and in no Q start.

**A control** counts when it completed and is eligible in the scorer. The import writes each folder's `declared.json`
with `"console": "base PS5, docked, 1x"`. Without a declaration the scorer marks every start not eligible: that was
D0's case, read raw. **An arm start** counts when it completed.

**Minimums:**
- **Fewer than 7 eligible controls:** rerun controls first, or the batch is called short (`MINC` 7).
- **Fewer than 6 Q starts counting and nothing moved:** hold.

**Reruns:** as every batch since B, a start without the whole-cache restore, or in the FAST state, doesn't count and is
rerun at the end. A hang stops the runner and is rerun at the end. A crash in Q is a result and isn't rerun.

## Numbers
**The seven**, as L5's:
1. graphics refusals to script_end;
2. the largest block at the black;
3. seconds under 16 MiB;
4. the worst frame after the black;
5. load length;
6. field-walk fps;
7. the after-black window worst: the median, over the windows after the black, of each window's worst frame.

**Also:** crashes and their kind (the 1080p buffer refusal, a lost memory wait, other). Distinct failed image shapes
beside the refusals.

**Reported per start, not tested:** the census at the black (out, heap, fragmented, VMA slack), and the pool walk at
refusals (`eglog/poolwalk.py`: free and pieces at the first walk after the black).

## The calls (Q against the 8 controls, two-sided permutation)
With 8 against 8 the smallest two-sided p is 2/12,870, about 0.00016.
- **Moved:**
  - a crash in Q when no control crashed; or
  - p < 0.01 on any of the seven, either direction.
- **Quiet:** "removed together, no change seen (docked, field, warm)". Each of the 25 is then quiet docked as well as
  handheld, and phase 4 can call it removable on this route.
- **Moved: 9c is split** by memory families, frozen before its first start, as 9a was:
  - the holds;
  - the reserves;
  - the heap;
  - the pipelines;
  - the texture cache;
  - JIT and the kernel.

  Each family runs against docked controls. The design's schedule puts this split on Sun 13 (families) and Mon 14
  (singles).
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes didn't.
- **Stop:** two crashes in Q end the arm; the controls go on.

## Expected, written before start 1 (inferred, not measured)
- **Most likely moved, toward less room.** Handheld, the 25 each moved nothing because the control had room at the
  black. Docked, D0's controls already spend ~3 minutes under 16 MiB and take 55 refusals.
  - The holds, the reserve floor, the reserved tables and the pipeline gate exist to keep margin at the load. With them
    off, refusals, time under 16 MiB and the worst stall should rise.
  - **A crash at the load is the main risk.** That's the 1080p buffer refusal or a lost memory wait: the two kinds
    Vampinity saw docked on T191/T196.
- **Field-walk fps:** unchanged. These are load and memory lines, and L5's m moved nothing on the walk.
- **If Q is quiet,** docked play is not where these 25 lines earn their keep on this route.

## What this can and can't see
It speaks for the gate load on this route, docked 1x, from a warm start, through the field walk. It doesn't speak for:
- handheld (9B speaks for that);
- long play;
- another firmware;
- the picture.

Identical controls give a false move on one of the seven numbers in about 4.8% of arms.

## Console notes
- **Docked is a menu setting** that the runner doesn't touch. Set docked, 1x before the sitting, and back to handheld,
  1x right after: the next L5S sitting's check compares the menu and would stop.
- **When:** a console-free slot by day, not a night of L5S. Not the day a store pair is built (the Pi holds about four
  copies; 9C needs only ws2). The design pencilled Tue 8; the earliest now is a day without a store build this week.
- After a console restart, wait about 2 h before the sitting.
