# Phase 4, batch L4: lane 4's first mix, the rules

FROZEN: 2026-11-29 22:16 UTC, before start 1 and before any folder was made. Don't edit: the hash is in every header.

Lane 4 is the control's lines that leave the shader store as it is and that no batch has taken out yet: 30 lines in
the phase 4 map (`sessions/2026-11-22/findings/PHASE4-LINES.md`, boxes 4a-4j). Vampinity's phase 4 ledger (PR 27)
gives 21 of them "never tested alone" and 9 "unknown, weak" (1-2 starts on T51-T98 builds). Lane 4 was Vampinity's
from 22 Nov; GrowingBlackBeans takes it from 29 Nov (D2), on this console with the runner.

**Two lines are not in this batch:**
- `EDEN_NX2_TRANSCODE_WAIT` changes the shader store: it is in the alpha's `TranslationSwitches`
  (`vk_pipeline_prep.cpp:61`), although the ledger says no. It goes to lane 5. (A correction to the ledger and the map.)
- `EDEN_NX2_OOT_DYNAMIC_FPS` waits for the second mix: its one start without it never saw play begin (t61-i run328),
  and a start that hangs stops the whole runner night. Why it stopped is read at the desk first.

So 28 lines, in 24 units (a line and the lines that only tune it are one unit; PIN and PLACE are one, as the ledger
says), in 7 arms. Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route
(c4fada64155f), the whole cache restored before every start (the runner's `--warm-copy`). The control is the control
env as it is. 40 starts: 12 controls and 4 of each arm, in four rounds whose arm order runs forward, back, forward,
back, so every arm has the same mean place (C p q C r s t C u v | C v u C t s r C q p | C p q C r s t C u v |
C v u C t s r C q p). No more than three arm starts come in a row. One run on the runner, `--warm-copy`; batch B's
amendments 2 and 3 apply (how the runner runs a start).

## The design: a group screen, run twice
Arms p-u are groups: each takes out up to four units, **at most one from each family** (driver cache, pipelines,
texture cache, game patches, threads, JIT, mesh, loading), so a group that moves points at no one family. Arm v is one
unit alone: taking it out adds about 480 MiB of heap use, which would hide whatever it was grouped with. This batch is
the first mix. The second mix, frozen after this read and before its first start, puts every unit with new partners.

| arm | units taken out (the lines) | what is really off (read in T186's source and the ledger) |
|---|---|---|
| p | UP_PREP_UNREAD_HANDLE; UP_DRIVER_CACHE_EVERY; UP_AREA_BUDGET; UP_OOT_FAST_LOOKUP | a kept shader that never read a texture handle is thrown out for it (26-96 ms rebuilds); the driver cache is written only as the driver decides, not every 1,024 new pipelines; the area-change cleanup no longer deletes about what the burst brought in; the game's name compares go byte by byte |
| q | PIPELINE_MEMORY_GATE_MIB, _MS, _WORKERS; MESA_SHADER_CACHE_MAX_SIZE; UP_STALE_TARGETS; UP_OOT_POLL_BACKOFF | builds no longer take turns below 1,024 MiB free; the driver's disk cache cap goes from 8 GB to its default; render targets drawn over and idle 10 frames stay; the game's resource thread no longer sleeps after an empty check |
| r | UP_SHADER_REMOVAL_REFRESH; RADV_PS5_DISK_CACHE_SKIP_KNOWN; UP_TC_SHORT_COLLECT; PS5_PIN, PS5_PLACE | stages aren't looked up again after programs are freed; the disk cache compresses writes it already holds; idle images under the collector's 1,024 MiB floor stay when the pool is short; the threads keep the system's placement |
| s | UP_KEEP_BOOT_PIPELINES, _FLOOR_MIB; RADV_PS5_DISK_CACHE_PUT_NEW; UP_TC_OOM_SPARE_FRAMES; JIT_DISPATCH_BITS | boot pipelines may be evicted before first use; the disk cache takes objects that aren't new; the out-of-memory cleanup spares images used in the last 3,600 frames instead of 60; the JIT lookup table is the full size (about 16 MiB a core, about 90 MiB more) |
| t | UP_FIRST_START_LIST_WRITE; RADV_PS5_DISK_CACHE_ZLIB_LEVEL; UP_FRITCHII_WIDEAFF | the used-pipeline list isn't written; the disk cache compresses at the default level instead of 1; the game's threads keep their own core masks |
| u | UP_IR_FREE_RUNTIME; JIT_CACHE_MIB; NX2_RADV_MESH_COMPUTE_LATE_DEREFS; RADV_PS5_DISK_CACHE_DRAIN_EXIT | builds during play keep their IR until the driver compile returns; each core's JIT cache is the size it was built with, not 256/192/192 MiB; the driver no longer lowers indirect reads late for mesh-as-compute; no drain of the disk cache queue at exit |
| v | NUP_CACHE_MIB | the cache of unpacked game files is capped at 512 MiB, not 32 (`nup_container.cpp:794`, `shader_set.cpp:130`) |

## What counts
- A start: the warm boot (80,770 known, 3 own records, Total Pipeline Count 4). No arm prints a line of its own, so the
  env that ran is checked by the runner's env stop and the import (each start's env against its folder's).
- A control: that, completed, and control_eligible in the scorer, **or** cut at the close only (L7 amendment 2, point
  6: `end_kind log_cut` past script_done + 10 s, under the whole-cache restore). An arm start: that, and completed. A
  bad quit after script_end keeps an arm start's count.
- **The state rule** (L7 amendment 2, points 1, 4, 5): a start whose median ring k words a frame over its 5 s windows
  from 90 to 140 s is under 110k is FAST and doesn't count; it's rerun at the end. The runner stops at the first one.
  If every FAST start is in one arm and the controls around it read normal, the batch stops for the user's call: it
  may be what the arm does.
- Read against this batch's eligible controls only. **Fewer than 10: rerun controls, or the batch is called short.**
- A runner start without the whole-cache restore doesn't count and is rerun at the end. A hang stops the runner; the
  rest is planned from the next number, the hung start rerun at the end. A start that doesn't count and didn't crash
  is rerun at the end, its first files kept aside. A crash in an arm is a result and isn't rerun.
- **If the night ends early:** after start 20 every arm has 2 starts and there are 6 controls. The rest runs the next
  night in the same order; the read waits for all 40.

## Numbers
As batches A, B, C and L7: survival read apart; six tested (graphics refusals to script_end, largest block at the
black, seconds under 16 MiB, worst frame after the black, load length, field-walk fps; scorer 10); distinct failed
image shapes beside the tries. Reported, not tested: u's closes (the runner's seconds from test-quit to the app
closed, and the end kind), since its drain line acts only at exit.

## The calls
- **Moved:** a crash in an arm when no warm control crashed, or a two-sided permutation p < 0.01 on any of the six.
  - For a group (p-u): "moved in the first mix". Every unit in it goes into the second mix with new partners; a unit
    that moves in both mixes is taken out alone.
  - For v: "moved" (it is one unit), as an L7 arm.
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes don't.
- **Quiet:** for a group, "quiet in the first mix" for each of its units; a unit reads "removed, no harm seen" only
  when it is quiet in both mixes (no line of its own shows any unit acted). For v: "removed, no harm seen". Never
  "cleared".
- **Hold:** fewer than 4 arm starts count and it isn't moved.
- **Stop:** two crashes in an arm end that arm; a start of that arm the runner runs after its second crash is not read.

## Expected, written before any start (inferred, not measured)
- v: up to about 480 MiB more heap held by unpacked files: less room at the black, maybe more refusals.
- s: about 90 MiB more for the JIT table, and images spared for 60 s instead of 1 s in the out-of-memory cleanup: less
  room at the black.
- q and r: no memory gate (q), and the idle-image floor kept (r): more refusals or less room near the load.
- r and t: thread placement and core masks: field-walk fps could move either way (T52's placement test: no gain).
- p, t, u: small; the driver-cache lines act mostly across starts, which the whole-cache restore resets.

## What this can and can't see
As batches A, B and L7: identical controls give a false move in about 3-4% of arms, so with seven arms about one batch
in four shows one: that is what the second mix is for. It speaks for the gate load on this route, handheld, from a
fresh start; not for long play, docked, another firmware, or the picture. Nothing is adopted or removed: phase 4
explains the control.
