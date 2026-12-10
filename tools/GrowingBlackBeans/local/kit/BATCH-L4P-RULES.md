# Phase 4, batch L4P: lane 4's partners, each alone, the rules

FROZEN: 2026-12-01 20:23 UTC, before start 1 and before any folder was made. Don't edit: the hash is in every header.

L4S (`BATCH-L4S-RULES.md`, read in PR #55) took the nine units that moved in both of lane 4's mixes out alone. Three
moved alone (placement, JIT_DISPATCH_BITS, UP_STALE_TARGETS), five didn't, and the ninth can't act on this route. That
leaves five mix moves that no single explains, and the mix reads had credited each group's other units to the
double-movers. This batch takes those other units out alone, one each, to say whether any carries a move:

| mix group | its open move | partner units in this batch |
|---|---|---|
| L4 q | refusals, worst after the black | a |
| L4 s | refusals, at the black, load | b |
| L4B d | at the black | d, e |
| L4B e | at the black | f, g |
| L4B g | load | none: its partners alone were j quiet and k under the bar; the third can't act here |

**Each unit has already been removed once in the other mix with no harm seen** (the gate in L4B a, keep boot in L4B f,
list write and wide affinity in L4 t, driver cache every in L4 p, IR free runtime in L4 u). So each has one quiet
removal and one move it may or may not carry.

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), the whole
cache restored before every start (the runner's `--warm-copy`). The control is the control env as it is. 36 starts:
12 controls and 4 of each of 6 arms, in four rounds whose arm order runs forward, back, forward, back, so every arm has
the same mean place (C a b C d e C f g | C g f C e d C b a, twice). No more than two arm starts come in a row. One run
on the runner, `--warm-copy`; batch B's amendments 2 and 3 apply. About 7 h at L4B's 11.3 minutes a start.

## The arms (each one unit, taken out alone)
| arm | lines taken out | what is really off |
|---|---|---|
| a | PIPELINE_MEMORY_GATE_MIB, _MS, _WORKERS | builds no longer take turns while less than 1,024 MiB is free (the three lines are one unit, as in both mixes) |
| b | UP_KEEP_BOOT_PIPELINES, _FLOOR_MIB | pipelines the boot built may be evicted before a draw has used them |
| d | UP_FIRST_START_LIST_WRITE | the used-pipeline list (`first_start.list`, key hashes in first-use order) isn't kept or written |
| e | UP_DRIVER_CACHE_EVERY | the driver's pipeline cache is written only when the driver decides, not every 1,024 new pipelines in play |
| f | UP_IR_FREE_RUNTIME | builds during play keep their translated IR until the driver compile returns |
| g | UP_FRITCHII_WIDEAFF | the game's threads keep their own core masks instead of all six guest cores |

f was first marked Vampinity's (box 4j); lane 4 has been ours since 29 Nov, and f was already removed in L4 u (PR #54).

## Proof
Each unit prints a line in every control, read in L4S's 12 controls and in the 8 mix starts that removed it (present
in 12 of 12, absent in 8 of 8, each):
- a: `EDEN_PIPELINE_MEMORY_GATE: builds take turns under 1024 MiB free` (eden_log, at the boot);
- b: none of its own. heap.log's echo `EDEN_ENV EDEN_UP_KEEP_BOOT_PIPELINES=1` (the app read the line), so b's best
  quiet verdict is "removed, no harm seen";
- d: `EDEN_UP_FIRST_START_LIST_WRITE: on` (eden_log, at the boot);
- e: `EDEN_UP_DRIVER_CACHE_EVERY=1024: the driver pipeline cache is written every` (eden_log, at the boot);
- f: the 6 `EDEN_UP_IR_FREE: compute shader … (GPU thread): … freed before its driver compile` lines (eden_log,
  about 78 s);
- g: the 13 `EDEN_UP_FRITCHII_WIDEAFF: thread … mask … -> 0x3f` lines (eden_log).

An arm's start must lack its line, and every other start must show it, or the start doesn't count. For a, d, e, f and
g the line is the unit's own; their best quiet verdict is "removed, no change seen (handheld, field)".

## What counts
As L4S and L7W, unchanged:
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
tries. A number missing in any start of an arm isn't tested for that arm, and the read says so. Reported per arm and
not tested: a, the gate's own report (builds waited, ms); e, the driver cache writes (when, MiB, seconds); f, the IR
frees (count and MiB).

## The calls
- **Moved:** a crash in an arm when no warm control crashed, or a two-sided permutation p < 0.01 on any of the six.
  With 4 against 12 the smallest two-sided p is 1/1820, about 0.0005.
- **Moved alone, on its group's open number:** the unit carries that move, and the read credits it. **Moved alone on
  another number:** named in the read, not credited.
- **Quiet alone:** "removed, no change seen" (a, d, e, f, g) or "removed, no harm seen" (b).
- **Retries moved, not memory moved:** refusals are the only number that moved and the distinct shapes don't.
- **Hold:** fewer than 4 arm starts count and it isn't moved. **Stop:** two crashes in an arm end that arm.

## Expected, written before any start (inferred, not measured)
- a: little or nothing. On this route the gate barely acts: in each of L4S's 12 controls, 1 of about 950-1,040 builds
  waited, for 2-4 ms in all. So a can hardly carry L4 q's refusals or worst frame.
- b: if boot pipelines are evicted before use, rebuilds in play: more refusals or a longer load. The likeliest of the
  six to carry a move (L4 s's).
- d: nothing in play. The list is about 1,340 key hashes (about 1,150 graphics, 80 mesh, 110 compute), written at the
  close.
- e: the one write in play goes: about 18 MiB, 1.4 s, some 20 s after the black (1,030-1,050 pipelines). Perhaps a
  little more room just after the black, or a better worst frame; at the black itself, probably nothing.
- f: up to about 240 MiB more held at the six builds near 78 s (31.8 to 48.2 MiB of IR each), freed when each compile
  returns. Little at the black, about 70 s later, unless the pool keeps what it grew.
- g: 13 threads keep the masks the game gave them (most two cores, 0x6) instead of all six: like placement, perhaps a
  field-walk move, either way.

## What this can and can't see
Identical controls give a false move in about 3-4% of arms, so with six arms about one batch in five shows one. It
speaks for the gate load on this route, handheld, from a fresh start; not for long play, docked, another firmware, or
the picture. Nothing is adopted or removed: phase 4 explains the control.
