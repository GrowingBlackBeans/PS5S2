# Phase 4, batch 9B: every same-store quiet line off together, and TRUST_COPY alone, the rules

FROZEN: 2026-12-03 17:40 UTC (3 Dec, local), on the user's OK, before start 1 and before any folder was made. Don't edit: the
hash is in every header. The draft before is `BATCH-9B-RULES.draft.md`. Runs after DG and I1 are read.

**This is a test, not a removal.** Taking a line out here asks what it does; it does not propose dropping it from any
play settings. Whatever 9B finds, the play settings (v4.0, v4.0b) change only through Vampinity (his review of #58,
3 Dec), and a quiet result is no reason to switch a line off.

## Why
Phase 4 took most of the control's same-store lines out one unit at a time, or in mixes, and called 38 of them quiet.
"Quiet alone" doesn't show that they're quiet together: two lines that cover for each other look quiet one at a time.
Lane 4 also left five mix moves that no single unit carries (L4 q, L4 s, L4B d, e, g). This batch takes all 38 out at
once. If nothing moves, they are quiet together too. If something moves, it is split by halves until it's found.

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), the whole
cache restored from ws2 before every start (`--warm-copy`). The control env, unchanged. 16 starts in one sitting on
the runner: 8 controls, 4 of arm n and 4 of arm t, in this order:

`C n t C C n t C C t n C C n t C`

Mean places: C 8.5, n 8.25, t 8.75; never more than two arm starts in a row. About 3.5 h. Batch B's amendments 2 and 3
apply; a control cut at the close counts (`CUT_CLOSE_OK`).

## The arms
**n, every same-store quiet line off together** (38 lines, each unset, so each takes its own default):

| from | unit | lines | its call |
|---|---|---|---|
| A x | load hold | `UP_LOAD_HOLD`, `UP_LOAD_HOLD_FREE_MIB` | quiet alone (#47) |
| A y | heap hold at load | `UP_HEAP_HOLD_AT_LOAD`, `_REFILL_MIB`, `_SPARE_MIB` | quiet alone (#47) |
| B x, y, z | reserve floor; reserved tables; DMA scratch | `GUEST_RESERVE_FLOOR`; `UP_RESERVE_TABLES`; `UP_DMA_SCRATCH_MIB` | quiet alone (#48) |
| C x, y, z | scratch release; keep arenas; report thread | `AREA_CHANGE_SCRATCH_RELEASE`; `HEAP_KEEP_ARENAS`; `MEMORY_REPORT_THREAD` | no harm seen (#49) |
| L7 x, z | preload all; IR free at boot | `NX2_PRELOAD_ALL_PIPELINES`; `UP_IR_FREE` | no harm seen (#52) |
| L7W b, d, f, g | four JIT lines | `JIT_FCMP_ADC`, `JIT_CHECKBIT_FLAGS`, `JIT_R13`, `JIT_PAGE_REUSE` | no harm seen (#57) |
| L4S b, e, f, g, j | five lane 4 singles | `UP_OOT_POLL_BACKOFF`, `UP_TC_SHORT_COLLECT`, `UP_TC_OOM_SPARE_FRAMES`, `MESA_SHADER_CACHE_MAX_SIZE`, `RADV_PS5_DISK_CACHE_PUT_NEW` | no harm seen (#55) |
| L4P a-g | the six partners | `PIPELINE_MEMORY_GATE_MIB`, `_MS`, `_WORKERS`; `UP_KEEP_BOOT_PIPELINES`, `_FLOOR_MIB`; `UP_FIRST_START_LIST_WRITE`; `UP_DRIVER_CACHE_EVERY`; `UP_IR_FREE_RUNTIME`; `UP_FRITCHII_WIDEAFF` | quiet alone (#58); keep boot not exercised |
| L4 + L4B | quiet in both mixes | `RADV_PS5_DISK_CACHE_ZLIB_LEVEL`, `UP_AREA_BUDGET`, `UP_OOT_FAST_LOOKUP`, `NX2_RADV_MESH_COMPUTE_LATE_DEREFS`, `JIT_CACHE_MIB` | quiet twice (#54) |
| L4B j | transcode wait | `NX2_TRANSCODE_WAIT` | quiet alone (#54) |
| L6 w | kernel resource cap | `KERNEL_RESOURCE_MIB` | no harm seen, not exercised (#59) |

None of the 38 renames the shader store: none is in the alpha's store list, except `TRANSCODE_WAIT` and
`PRELOAD_ALL_PIPELINES`, which the source-stamp mode (on in the control) leaves out of the name. So every start boots
the warm store (80,770 known, 3 own records, Total Pipeline Count 4).

What comes off with them (read in T186's source for their batches): with the reserve floor out, `JIT_RESERVE_LEND` can
lend nothing (B's rules); with load hold out, its drain step goes too, while pressure drain stays on.

**t, `GBB_TRUST_COPY` alone** (`=1` unset). Ours (issue 21), never tested alone. It is outside the store list, so it
keeps the store (lane 5 triage, 3 Dec). With it on, a command entry on pages no GPU work wrote is parsed from the words
copied at submit, also after a semaphore wait or a suspension; off, those resumes read memory again. Its source comment
gives the reason: run a frame ahead, the game rewrites the same ring for the next frame, and reading memory at a resume
took those words for this frame's (then `std::bad_alloc` on the GPU thread). The control waits for every frame (frame
ahead was taken out in v4.0), and with the full wait the words never changed before the parse (0 of 7,675,038 copies
read again).

**Not in n, and why:**
- **Moved when taken out (keep on):** guest swap, the pressure pack, R×C, pressure drain and drain at area, the
  code-memory reserve 256, `JIT_TABLE`, `JIT_FREE_MOVES`, `UP_STALE_TARGETS`, `JIT_DISPATCH_BITS`, placement
  (`PS5_PIN`, `PS5_PLACE`), the unpacked-file cache cap (`NUP_CACHE_MIB`).
- **Holds:** `UP_TABLE_RESERVE` (moved once, not repeated, #51) and `NX2_OOT_DYNAMIC_FPS` (the walk stalls without it).
- **Explained without a start:** `UP_SHADER_REMOVAL_REFRESH` (can't act on this route), `RADV_PS5_DISK_CACHE_SKIP_KNOWN`,
  `UP_PREP_UNREAD_HANDLE`, `RADV_PS5_DISK_CACHE_DRAIN_EXIT` (never printed).
- **Batch D's wait lines,** including DG's G: read on another firmware (#53); DG is G's confirm.
- **Lane 5's store lines and the upscale network:** they rename the store (the three mixes; the network is Vampinity's).
- **Lanes 0, 2 and 7's accepted lines:** decided without a start in phase 4.

## What counts
- A start: the warm boot (80,770 known, 3 own records, Total Pipeline Count 4), and the env that ran checked against the
  folder's (the kit's settings check from heap.log's echo).
- **Proof that n took:** none of the 38 is echoed in an n start's heap.log, and all 38 are echoed in every control.
  Its own lines are reported too: the gate's boot line, the list-write line, the every-1,024 line, IR free at runtime
  and wide affinity's 13 thread lines, each in every control and in no n start.
- **Proof that t took:** heap.log's `EDEN_ENV EDEN_GBB_TRUST_COPY=1` echo in every control and in no t start. It prints
  nothing else, so t's best quiet verdict is "no harm seen".
- A control: completed and eligible in the scorer. An arm start: completed. **Fewer than 7 eligible controls: rerun
  controls first, or the batch is called short.**
- As every batch since B: a start without the whole-cache restore, or in the FAST state, doesn't count and is rerun at
  the end; a hang stops the runner and is rerun at the end; a crash in an arm is a result and isn't rerun.

## Numbers
The six, as every field batch (scorer 10): graphics refusals to script_end, the largest block at the black, seconds under
16 MiB, the worst frame after the black, load length, field-walk fps. Distinct failed image shapes beside the refusals.
Reported per start, not tested: the census at the black (out, heap, fragmented, vma slack).

## The calls (each arm against the 8 controls, two-sided permutation)
With 4 against 8, the smallest p is 1/495 one-sided, about 0.004 two-sided.
- **Moved:** a crash in the arm when no control crashed, or p < 0.01 on any of the six, either direction.
- **n quiet:** "removed together, no change seen (handheld, field, warm)". The 38 are then quiet together on this
  route, and **lane 4's five open mix moves were not pairs of quiet units.** They were false moves, or pairs that need a
  moved unit, which stays on here. This batch can't tell those last two apart.
- **n moved: split by halves.** A follow-up batch takes out two halves of the 38 (by family, frozen before its first
  start), each 4 against 8; the half that moves is halved again. If the number that moves is one of an open lane 4 mix
  move's numbers, the halves keep that mix's quiet units together.
- **t:** moved, or "removed, no harm seen" at best.
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes didn't.
- **Hold:** fewer than 4 arm starts count and it isn't moved. **Stop:** two crashes in an arm end that arm.

## Expected, written before start 1 (inferred, not measured)
- **n:** most likely quiet. The 38 each moved nothing alone, and most act at boot or at the load in small ways. The
  likeliest to show together are the memory ones at the black: the holds, the reserve floor, the gate and the reserved
  tables. Each is small, but they could add up to more room or less at the black. A crash at the load is possible if
  the holds and the floor together leave the guest without its margin.
- **t:** quiet. With every frame waited for, the words at a resume are the same either way, so taking it out only adds
  re-reads at resumes; if anything moves it would be field-walk fps, slightly lower. A crash like issue 21's
  (`bad_alloc` on the GPU thread) is unlikely without frame ahead, but it is the failure to watch for.

## What this can and can't see
It speaks for the gate load on this route, handheld, from a warm start, through the field walk. Not for long play
(memory wears down there: 8b, 3 Dec), docked play, another firmware, or the picture. Identical controls give a false
move on one of the six numbers in about 3-4% of arms. With two arms, that's about one batch in fifteen.
