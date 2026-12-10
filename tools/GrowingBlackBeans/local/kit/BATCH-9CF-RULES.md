# Phase 4, batch 9CF: 9C split by memory family, docked: the rules (8 Dec 2026)

FROZEN: 2026-12-09 01:14 UTC (9 Dec), on the user's OK, before any folder or start. Don't edit: the hash is in every header. The draft before is `BATCH-9CF-RULES.draft.md`.
Model: L7W's split (`BATCH-L7W-RULES.md`), with 9C's docked setting and counting (`BATCH-9C-RULES.md`, sha1
36b382875b32). The arm letters are new; none clash with 9C's `q`.

## Why
9C (16 starts, docked, 8 Dec) took the 25 memory lines that phase 4 called quiet handheld out together, and it
**moved**. Only the field walk moved: 18.33 against 18.76 fps (−0.43, −2.3%), p 0.0002, with no overlap. None of the
six memory numbers moved, and nothing crashed. By 9C's frozen call, 9c is split by its memory families, each against
docked controls. This batch takes each family out alone, to say which carry the walk.

**The desk read before this batch** (`sessions/2026-12-08/findings/9c-read/READ.md`, logs only):
- the walk lost its time in the game's own worker code: guest CPU per frame +2.0 ms (+2.4%, p 0.002), in worker pools
  A (+0.9) and B (+0.7);
- unchanged: back busy, GPU per frame, the front's waits, pipelines built, texture-cache work, decompression.

So the read points at **JIT and kernel** first (`JIT_PAGE_REUSE`, a code-generation speed-up for guest memory accesses,
on in every control and off in every arm start), heap second, pipelines and the texture cache last. That is an
inference, and this batch tests it.

**The setting:** as 9C. Alpha T186 (01.219.028) as installed, base PS5, 13.60, the app's menu set to **docked, 1x**,
the warm field route (c4fada64155f), the whole cache restored from ws2 before every start (`--warm-copy`). The control
is the control env as it is, byte-identical to 9C's, D0's and L5's controls.

## The arms (each family taken out alone, each line unset so it takes its own default)
| arm | family | lines (control value) |
|---|---|---|
| h | load and heap holds | `UP_LOAD_HOLD` (8000), `UP_LOAD_HOLD_FREE_MIB` (2200/512), `UP_HEAP_HOLD_AT_LOAD` (20), `UP_HEAP_HOLD_REFILL_MIB` (96), `UP_HEAP_HOLD_SPARE_MIB` (64) |
| v | reserves | `GUEST_RESERVE_FLOOR` (32), `UP_RESERVE_TABLES` (1), `UP_DMA_SCRATCH_MIB` (11) |
| e | heap | `AREA_CHANGE_SCRATCH_RELEASE` (1), `HEAP_KEEP_ARENAS` (1) |
| p | pipelines | `NX2_PRELOAD_ALL_PIPELINES` (1), `UP_IR_FREE` (1), `UP_IR_FREE_RUNTIME` (1), `PIPELINE_MEMORY_GATE_MIB` (1024), `_MS` (2000), `_WORKERS` (1), `UP_KEEP_BOOT_PIPELINES` (1), `UP_KEEP_BOOT_PIPELINES_FLOOR_MIB` (256), `MESA_SHADER_CACHE_MAX_SIZE` (8G) |
| t | texture cache | `UP_TC_SHORT_COLLECT` (1024), `UP_TC_OOM_SPARE_FRAMES` (60), `UP_AREA_BUDGET` (1) |
| j | JIT and kernel | `JIT_PAGE_REUSE` (1), `JIT_CACHE_MIB` (256,192,192), `KERNEL_RESOURCE_MIB` (8) |

5 + 3 + 2 + 9 + 3 + 3 = 25: every line of 9C's q, each in exactly one arm.

**What comes off with them** (9C's note, by arm):
- v: with the reserve floor out, `JIT_RESERVE_LEND` can lend nothing;
- h: with the load hold out, its drain step goes too, while pressure drain stays on;
- j: page reuse acts only on the direct table, `JIT_TABLE=1`, which is not in any arm and stays on; with `JIT_CACHE_MIB`
  out the caches take their built sizes (9C's q: core 0 160 MiB, core 1 144, cores 2-5 96).

**None renames the shader store** (9C: source-stamp mode leaves `PRELOAD_ALL_PIPELINES` out of the name), so every
start boots the warm store.

## The order
36 starts in one sitting: 12 controls and 4 of each of 6 arms. The second half is the first half backwards:

`j h C v e C p t C t p C e v C h j C | C j h C v e C p t C t p C e v C h j`

- Every arm's mean place and the controls' is the same (18.5 of 36), as the kit requires since 6 Dec, so the order favours nothing. "JIT first" is the prediction below, not
  the run order.
- No more than two arm starts in a row. With 12 controls and runs of two, that allows one shape only: it starts and ends
  on arm starts and has two controls together at the middle (starts 18 and 19). Each half holds 6 controls and 2 of each arm.
- A first freeze with L7W's order (controls 17.5) was void before any plan or start: `sessions/2026-12-08/void-9cf-4337d6a3cdff/`.
- **Two plans, as 9C:** start 1 alone (to check docked), then 2-36.
- About 7 h at 9C's 11.7 minutes a start (175 minutes for 15). One night, by the schedule's "if 9C moves" branch:
  Mon 14.

## What counts
As 9C:
- **A start:** the warm boot (80,770 known, 3 own records, Total Pipeline Count 4); a docked boot (stderr's
  `launch: Console mode: Docked`; a start without it is void and rerun at the end, and the sitting stops at the first
  one); the env that ran checked against the folder's (heap.log's echo).
- **Proof each arm took:** none of its family's lines echoed in that arm's heap.log, all of them in every other start.
  Plus, by arm:
  - p: the gate's line (`EDEN_PIPELINE_MEMORY_GATE: builds take turns under`) in no p start and in every other start;
  - j: no `EDEN_JIT_PAGE_REUSE groups=` counter and no `EDEN_JIT_CACHE_MIB` line in a j start, and both in every other
    start (9C: present in all 8 controls, absent in all 8 q).
- **A control** counts when it completed and is eligible in the scorer (`declared.json` with
  `"console": "base PS5, docked, 1x"`, written by the import). **An arm start** counts when it completed.
- **Minimums:** fewer than 10 eligible controls: rerun controls first, or the batch is called short. Fewer than 3 of an
  arm's starts counting and nothing moved: that arm holds.
- **Reruns:** a start without the whole-cache restore, or in the FAST state, doesn't count and is rerun at the end. A
  hang stops the runner and is rerun at the end. A crash in an arm is a result for that arm and isn't rerun.
- **If the sitting ends early:** after start 18 every arm has 2 starts and there are 6 controls. 19-36 run another night
  in the same order, docked again, and the read waits for all 36.

## Numbers
**The seven, tested, as 9C:** graphics refusals to script_end; the largest block at the black; seconds under 16 MiB;
the worst frame after the black; load length; field-walk fps; the after-black window worst.

**Also:** crashes and their kind; distinct failed image shapes beside the refusals.

**Reported per start, not tested:**
- **the desk read's check:** guest CPU per frame on the walk, all threads and by pool (worker pools A and B, the main
  thread), from heap.log's `EDEN_GUEST_RUN` (`9c-read/guestcpu.py`);
- back busy and GPU per frame on the walk (eglog);
- as 9C: the census at the black and the pool walk at refusals.

## The calls (each arm against the 12 controls, two-sided permutation)
With 4 against 12 the smallest two-sided p is 1/1820, about 0.0005.
- **Moved:** a crash in an arm when no control crashed, or p < 0.01 on any of the seven, either direction.
- **Moved alone:** the family carries that part of 9C's move. The read gives its size (arm median against control
  median) beside 9C's −0.43 fps.
- **Quiet alone:** "removed, no change seen (docked, field, warm)". Each line of a quiet family is then quiet docked, and
  phase 4 can call it removable on this route.
- **None moves, or the sizes add to well under 0.43 fps:** the move is spread across families, each under what 4
  against 12 sees (9C's controls ranged 18.61-19.00, so 4 against 12 sees roughly 0.3 fps and up; a rough figure, not computed). The read says so, 9C's
  verdict stands for the 25 together, and nothing is rerun to chase it.
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes didn't.
- **Stop:** two crashes in an arm end that arm; the rest go on.
- **After a move:** the moved family's lines go to the singles (Tue 15 by the schedule). If j moves, its singles
  part `JIT_PAGE_REUSE` from `JIT_CACHE_MIB` and `KERNEL_RESOURCE_MIB`.

## Expected, written before start 1 (inferred, not measured)
- **j moves the walk, down about 0.3-0.45 fps, and guest CPU per frame rises** in both worker pools. Page reuse alone
  handheld (L7W g, 4 v 11) leaned the same way without being called (p 0.093), so j may carry only part of the 0.43.
- **e may move the walk a little** (`HEAP_KEEP_ARENAS` off could slow allocation in services the game's threads call),
  likely under what 4 v 12 sees.
- **h, v, p, t: quiet on the walk.** p and t would show as back-thread work, which didn't change in 9C.
- **No family moves memory.** 9C took all 25 out together and memory didn't move.
- **What would contradict the desk read:** a family that moves the walk without raising guest CPU per frame, or p or t
  moving the walk. Either goes in DELTAS and reopens the read.

## What this can and can't see
- Identical controls give a false move in about 3-4% of arms, so with six arms about one batch in five shows one.
- It speaks for the gate load on this route, docked 1x, from a warm start, through the field walk. It doesn't speak for
  handheld (9B, L7W), long play, another firmware, or the picture.
- **A test, not a removal:** nothing here changes the play settings; those change only through Vampinity.

## Kit and runner (made at the freeze)
- `batch_kit.py`: `BATCH['9CF']` with the six arms and their lines; ORDERS, MINC 10, CONSOLE/DOCKED/ECHO as 9C; the
  j and p proof lines.
- `automation/batch-9cf/`: freeze.py, make-plan.py (plans 01 and 02-36), import-run.py (9C's, docked check), RUN.md;
  `after.py` MENU for 9CF (D0's docked menu file).
- The 36 folders are made only after the freeze.
