# Phase 4, batch L4B: lane 4's second mix, the rules

FROZEN: 2026-11-30 10:34 UTC, before start 1 and before any folder was made. Don't edit: the hash is in every header.

Batch L4 (`BATCH-L4-RULES.md`, sha1 933454efc152, read 30 Nov: `sessions/2026-11-30/findings/L4-READ.md`) was lane 4's
first mix. q, r and s moved, p, t and u were quiet, and v moved and is settled as one unit. Its rules say: "The second
mix, frozen after this read and before its first start, puts every unit with new partners." This is that mix: the 23
units of p-u, each with partners it didn't have in L4, at most one per family, and at most one from any L4 group.

**Two units are added, each alone:**
- `EDEN_NX2_OOT_DYNAMIC_FPS` (arm h). L4 held it back because its one start without it (t61-i run328) never reached
  play. The desk read (30 Nov) found that run328's frames stop at about 79 s, on T61, 12.40, the pond route. On the
  same night run330 (another arm) froze the same way, and on T64 runs 335 and the controls 331 and 339 froze or
  crashed. So that start isn't evidence that the unit hangs. On T186 the boot prints "Ocarina of Time: Dynamic FPS
  on" when it's in (`nso.cpp:87`). The arm must lack that line and every other start must show it.
- `EDEN_NX2_TRANSCODE_WAIT` (arm j). **Correction to the L4 rules:** they moved it to lane 5 as a store line. That
  was wrong. With `EDEN_UP_SHADER_PREP_SOURCE_STAMP=1`, as in the control, the store hash skips it
  (`SkippedInSourceMode`, `vk_pipeline_prep.cpp:330`, which names it and PRELOAD_ALL_PIPELINES). L7's x arm already
  showed the store reused with PRELOAD_ALL_PIPELINES out (Vampinity, D2 discussioncomment-20010678). It is lane 4's.
  The kit's store check now applies the skip.

Each new unit gets one mix only, so it runs alone: a group move couldn't be traced to it. Alpha T186 (01.219.028) as
installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), the whole cache restored before every
start (the runner's `--warm-copy`). The control is the control env as it is. 44 starts: 12 controls and 4 of each of
8 arms, in four rounds whose arm order runs forward, back, forward, back, so every arm has the same mean place
(C a b C d e f C g h j | C j h g C f e d C b a, twice). No more than three arm starts come in a row. One run on the
runner, `--warm-copy`; batch B's amendments 2 and 3 apply.

## The groups
Families as in L4: driver cache (DC), pipelines (PL), texture cache (TC), game patches (GP), threads (TH), JIT, mesh.
Each unit's L4 group is in brackets.

| arm | units taken out (the lines) |
|---|---|
| a | PIPELINE_MEMORY_GATE_MIB, _MS, _WORKERS (q, PL); RADV_PS5_DISK_CACHE_ZLIB_LEVEL (t, DC); NX2_RADV_MESH_COMPUTE_LATE_DEREFS (u, mesh); UP_AREA_BUDGET (p, TC) |
| b | PS5_PIN, PS5_PLACE (r, TH); UP_PREP_UNREAD_HANDLE (p, PL); RADV_PS5_DISK_CACHE_DRAIN_EXIT (u, DC); UP_OOT_POLL_BACKOFF (q, GP) |
| d | JIT_DISPATCH_BITS (s, JIT); UP_FIRST_START_LIST_WRITE (t, PL); UP_DRIVER_CACHE_EVERY (p, DC); UP_TC_SHORT_COLLECT (r, TC) |
| e | UP_TC_OOM_SPARE_FRAMES (s, TC); UP_IR_FREE_RUNTIME (u, PL); MESA_SHADER_CACHE_MAX_SIZE (q, DC); UP_FRITCHII_WIDEAFF (t, TH) |
| f | UP_KEEP_BOOT_PIPELINES, _FLOOR_MIB (s, PL); RADV_PS5_DISK_CACHE_SKIP_KNOWN (r, DC); UP_OOT_FAST_LOOKUP (p, GP); JIT_CACHE_MIB (u, JIT) |
| g | UP_SHADER_REMOVAL_REFRESH (r, PL); RADV_PS5_DISK_CACHE_PUT_NEW (s, DC); UP_STALE_TARGETS (q, TC) |
| h | NX2_OOT_DYNAMIC_FPS alone (GP): the game's own fixed frame step, not the measured-time routine |
| j | NX2_TRANSCODE_WAIT alone (TC): with memory just refused, an ASTC decode starts anyway instead of waiting for the image's next use |

The suspects in each moved L4 group sit in different groups here, each with partners from quiet L4 groups where the
families allow: the memory gate in a, thread placement in b, the JIT table size in d, the out-of-memory spare in e,
the boot-pipeline keep in f. Each of the 12 units from q, r and s shares a group with at most two others from those
groups.

## What counts
As L4, unchanged:
- A start, a control (including L7 amendment 2's cut at the close), the state rule (median ring k words a frame over
  90-140 s under 110k is FAST, doesn't count, and is rerun at the end; the runner stops at the first one), and the
  reruns.
- Read against this batch's eligible controls only. **Fewer than 10: rerun controls, or the batch is called short.**
- h: the arm's starts must lack "Dynamic FPS on" and every other start must show it, or the start doesn't count.
- A hang stops the runner; the rest is planned from the next number. A hang in h is a result for h ("moved: harm the
  controls don't show") and isn't rerun.
- **If the night ends early:** after start 22 every arm has 2 starts and there are 6 controls. The rest runs the
  next night in the same order, and the read waits for all 44.

## Numbers
As L4: survival read apart; six tested (graphics refusals to script_end, largest block at the black, seconds under
16 MiB, worst frame after the black, load length, field-walk fps; scorer 10); distinct failed image shapes beside the
tries. A number missing in any start of an arm isn't tested for that arm, and the read says so.

## The calls
- **Moved:** a crash in an arm when no warm control crashed, or a two-sided permutation p < 0.01 on any of the six.
- **Across the two mixes, for each of the 23 units:**
  - Its L4 group moved and its L4B group moved: **"moved in both mixes"**. It is taken out alone next, as an L7 arm.
    When an L4B group moved on a number its L4 group didn't, the unit is still taken out alone, and the read says
    which numbers moved in each mix.
  - Exactly one of its groups moved: **"moved in one mix"**. Taken out alone only if no unit of that moved group
    moved in both mixes, since the group's move is otherwise explained.
  - Both quiet: **"removed, no harm seen"** (no line of its own shows any unit acted). Never "cleared".
- **h and j:** "moved" or "removed, no harm seen", as an L7 arm.
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes don't.
- **Hold:** fewer than 4 arm starts count and it isn't moved. **Stop:** two crashes in an arm end that arm.

## Expected, written before any start (inferred, not measured)
- a: as L4's q (more refusals, less room, long frames) if the memory gate is q's line.
- b: field walk down about 1.3 fps if thread placement is r's line.
- d, e, f: less room at the black and/or a longer load, if s's move is the JIT table, the out-of-memory spare or
  the boot-pipeline keep.
- g: quiet unless the stale-target cleanup carried part of q's move.
- h: field-walk fps or the walk's timing may change (the frame step); a hang is possible but nothing shows it.
- j: more lost decodes under pressure (failed image shapes up); the picture isn't measured.

## What this can and can't see
As L4: identical controls give a false move in about 3-4% of arms, so with eight arms about one batch in three shows
one. The two-mix rule is the guard: a unit is taken out alone only after it moves twice, or after its one moved
group has no other explanation. It speaks for the gate load on this route, handheld, from a fresh start; not for
long play, docked, another firmware, or the picture. Nothing is adopted or removed: phase 4 explains the control.
