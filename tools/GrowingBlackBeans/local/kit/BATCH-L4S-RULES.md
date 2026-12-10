# Phase 4, batch L4S: lane 4's singles, the rules

FROZEN: 2026-12-01 02:40 UTC (30 Nov evening, local), before start 1 and before any folder was made. Don't edit:
the hash is in every header.

Lane 4's two mixes are read (L4: `BATCH-L4-RULES.md`, sha1 933454efc152; L4B: `BATCH-L4B-RULES.md`, sha1
5c3bd38d129e; read of both: GHB `docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md`, PR #54). By their two-mix rule,
nine units moved in both mixes and are each taken out alone next, as L7 arms. Nine need 36 arm starts. A night holds
44 starts, and the shape that kept every arm's mean place equal with at most three arm starts in a row (L4B's) has room
for eight arms and 12 controls. **This batch takes eight of the nine.** The ninth, `EDEN_UP_SHADER_REMOVAL_REFRESH`,
goes with L7's w split in the next batch. It was chosen as the one to wait for these reasons:
- In each mix, its group's move has an explanation that fits a co-member: r's fps move goes with placement, and g's
  memory move goes with STALE_TARGETS and PUT_NEW, which both moved on memory in both mixes.
- POLL_BACKOFF and TC_SHORT_COLLECT are in the same position, but SHADER_REMOVAL_REFRESH is the one with a CPU-side
  action only (stages not looked up again after programs are freed), and phase 4 is memory first.

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), the whole
cache restored before every start (the runner's `--warm-copy`). The control is the control env as it is. 44 starts:
12 controls and 4 of each of 8 arms, in four rounds whose arm order runs forward, back, forward, back, so every arm has
the same mean place (C a b C d e f C g j k | C k j g C f e d C b a, twice). No more than three arm starts come in a
row. One run on the runner, `--warm-copy`; batch B's amendments 2 and 3 apply.

## The arms (each one unit, taken out alone)
| arm | unit taken out | L4 group / L4B group, what moved in each | what is really off |
|---|---|---|---|
| a | PS5_PIN, PS5_PLACE | r (fps) / b (fps) | the threads keep the system's placement |
| b | UP_OOT_POLL_BACKOFF | q (memory) / b (fps) | the game's resource thread no longer sleeps after an empty check |
| d | JIT_DISPATCH_BITS | s (memory, load) / d (memory) | the JIT lookup table is the full size (about 16 MiB a core, about 90 MiB more) |
| e | UP_TC_SHORT_COLLECT | r (fps) / d (memory) | idle images under the collector's 1,024 MiB floor stay when the pool is short |
| f | UP_TC_OOM_SPARE_FRAMES | s (memory, load) / e (memory) | the out-of-memory cleanup spares images used in the last 3,600 frames instead of 60 |
| g | MESA_SHADER_CACHE_MAX_SIZE | q (memory) / e (memory) | the driver's disk cache cap goes from 8 GB to its default |
| j | RADV_PS5_DISK_CACHE_PUT_NEW | s (memory, load) / g (memory, load) | the disk cache takes objects that aren't new |
| k | UP_STALE_TARGETS | q (memory) / g (memory, load) | render targets drawn over and idle 10 frames stay |

**Proof.** k's line prints in every start that has it: `EDEN_UP_STALE_TARGETS: N stale render targets deleted`, in
eden_log.txt (43-46 a start in L4B's completed starts, 0 in every start of group g). k's starts must lack it and every
other start must show it, or the start doesn't count. The other seven print nothing of their own on this route
that the kit reads, so the runner import's env check is their proof (the unit's lines absent in the arm, present in
every other start).

## What counts
As L4B, unchanged:
- A start, a control (including L7 amendment 2's cut at the close), the state rule (median ring k words a frame over
  90-140 s under 110k is FAST, doesn't count, and is rerun at the end; the runner stops at the first one), and the
  reruns.
- Read against this batch's eligible controls only. **Fewer than 10: rerun controls, or the batch is called short.**
- A hang stops the runner; the rest is planned from the next number. A hang in an arm is a result for that arm
  ("moved: harm the controls don't show") and isn't rerun.
- A start whose script stops before the field walk ends (as L4B's h) doesn't count for the six numbers. If it happens
  in all four of an arm's starts and in no control, the arm is "moved: the route can't be driven".
- **If the night ends early:** after start 22 every arm has 2 starts and there are 6 controls. The rest runs the
  next night in the same order, and the read waits for all 44.

## Numbers
As L4B: survival read apart; six tested (graphics refusals to script_end, largest block at the black, seconds under
16 MiB, worst frame after the black, load length, field-walk fps; scorer 10); distinct failed image shapes beside the
tries. A number missing in any start of an arm isn't tested for that arm, and the read says so.

## The calls
- **Moved:** a crash in an arm when no warm control crashed, or a two-sided permutation p < 0.01 on any of the six.
  With 4 against 12 the smallest two-sided p is 0.0011.
- **Moved alone, after moving in both mixes:** the unit carries that move in the control. The read gives its size
  (arm median against control median) and says which mix numbers it explains.
- **Quiet alone, after moving in both mixes:** "removed, no harm seen alone". Its mix moves are then credited to
  the partners that moved alone. If no partner in that group moved alone either, the read says the group's move is
  unexplained, and that's a question for the next batch.
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes don't.
- **Hold:** fewer than 4 arm starts count and it isn't moved. **Stop:** two crashes in an arm end that arm.

## Expected, written before any start (inferred, not measured)
- a: field walk down about 1.3-1.4 fps (both mixes).
- b: quiet. Placement explains b's fps move, and q's memory move fits the gate, MESA or STALE_TARGETS better.
- d: less room at the black, about 90 MiB, and perhaps a longer load. That's under what 4 against 12 reliably sees
  (the controls span about 250 MiB), so possibly quiet.
- e: quiet, or a little less room at the black.
- f: less room at the black and more refusals (images of the last minute kept under pressure).
- g, j: less room at the black and/or a longer load, if the driver's disk cache work is s's or g's move.
- k: more refusals, less room and long frames (q's signature), if the stale-target cleanup is q's line.

## What this can and can't see
Identical controls give a false move in about 3-4% of arms, so with eight arms about one batch in three shows one.
Each of these units has moved twice already, so a move here is the third look. It speaks for the gate load on this
route, handheld, from a fresh start; not for long play, docked, another firmware, or the picture. Nothing is adopted
or removed: phase 4 explains the control.
