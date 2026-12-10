# M1: the control's memory lines, off by family (design, 20 Nov 2026)

Phase 4, handheld, our half: explain the control's memory lines that are on. Alpha T186 (release eboot), 13.60,
handheld 1x, warm field route, whole cache restored before each start. Read each arm against the warm field floor
(WF2-5, `floors-warm-field-2026-11-19.json`) with `stk_gate.py`, four starts a side.

**The whole-family question is open** (PR #27, comments 7039580408 and 7040565323, 20 Nov; posted four minutes
after #27 merged, so still unanswered). His method puts at most one member per family in a group; ours turns a
whole family off in one arm. **M1A does not wait for it** (revised 20 Nov): the swapper and its 7 tuning lines are
one member under his own parent rule (every pack line is gated on swap mode 2 or 3 in `guest_memory_service.inc`
4522-4530), so M1A is now those 8 lines, with `EDEN_NX2_CRAM_RESERVE_MIB` left on (a reserve that exists without
swap: its own member). B-F still wait for his answer or get split into members.

**Fresh warm controls: parked** (the user, 20 Nov). Arms read against WF2-5 from 19 Nov. If an arm's numbers look
odd in a way a drift would explain (a changed boot line, or field fps off on both numbers), a control comes back first.

## Sources
- Families and status: Vampinity's ledger, GHB PR #27 `docs/Vampinity/control-switch-ledger-2026-11-19.json`
  (49 memory rows in 10 families; our control matches it except `EDEN_GUEST_SWAP_AHEAD_MIB`, 2048 not 12288).
- Reach check: each switch's log lines found in the alpha's source and counted in WF2-5 (20 Nov). "Acts" = a line
  that only prints when the switch does something; "set" = only the env echo.
- Store check: `vk_pipeline_prep.cpp` `TranslationSwitches` names four memory switches. Flipping any of them changes
  the shader store's name, so the warm store would not load (Vampinity's rule 7).

## The arms

Rule for an arm: remove the family's lines from the control env; a parent goes with its tuning lines (even those
marked skip, which would have nothing left to tune). Lines marked skip that stand alone stay on.

| arm | family | lines off | reach in WF2-5 | store |
|---|---|---|---|---|
| **M1A** | guest swap (the swapper, one member) | 8: `GUEST_SWAP=3`, `_AHEAD_MIB`, `_RECLAIM`, `_COLD_S`, `UP_PACK_PRESSURE_MS`, `_MIB`, `_COLD_S`, `UP_PACK_ON_REFUSAL`. `NX2_CRAM_RESERVE_MIB` stays on | acts: swapper (went_out ~5,000 per start), reclaim (93-137 slots), pack passes (1,631-2,240, 3.5-3.9 GiB freed), on-refusal; ahead and cram only indirectly; cold_s has no line | warm |
| M1B | loads | 9: scratch release, heap hold at load (+ refill, spare), load hold (+ free MiB), reserve tables, table reserve, DMA scratch | 7 print their working lines; the spare is taken once per start; scratch release has **no proof line** | warm |
| M1C | waits | 5 (heap wait stays: verdict holds) | JIT commit wait acted once (WF3, 80 ms); wait reclaim prints; guest-write and new waits **never acted**; block-wait trim **no proof line** | warm |
| M1D | heap, without sparse | 4: keep arenas, kernel resource, report thread, heap rescue | report thread acts; keep arenas only indirectly; **kernel resource unclear** (logs say "of 25 MiB", never 8: it may not take) | warm |
| M1E | drain | 3: pressure drain (+ pending MiB), drain at area | acts: up to 526 MiB freed per drain, 30-42 drains per start | warm |
| M1F | guest reserve | 3: reserve floor, JIT reserve lend, lend under floor | floor acts (refusals name the 64 MiB target); lend under floor prints; JIT reserve lend **never acted** | warm |
| hold | guards | 2: bad-alloc backstop, OOM retry | **neither fired** in WF2-5. Off can only show harm; run last if at all (rule 6) | warm |
| hold | store-name four | `GMMU_SPARSE` (heap), `PS5_LAZY_PRESENT`, `VMA_BLOCK_MIB` (driver), `NX2_NO_UPLOAD_STORE` (GPU lists); `RADV_PS5_INTERNAL_RESERVE_MIB` (driver) goes with its family | **none has a proof line**; the RADV reserve holds 64 MiB and never serves | **new store**: cold arms against the cold floor FC2-5, or a store per arm (~2 h each) |
| skip | load window (8), heap wait | — | verdicts hold | — |

Order: A (biggest) → B → C → D → E → F, one at a time. Six warm arms are 24 starts.

## Decision rules (written before any start)
- **Worse beyond the noise** (the gate says worse, real or likely, on any stable or fast number) → split the family:
  its members one at a time, starting with the one whose reach line moved most.
- **Quiet** → "screened as a family, no harm seen" in the ledger. Never "cleared": only a count line clears a switch.
- **Better** → recorded, nothing adopted (the user's rule until the programme ends); a member split follows.
- **After the first start:** check its boot line (80,770 reused), that the family's lines are gone from
  `EDEN_GBB_ENV`, and that the swapper's lines are absent (`EDEN_SWAP mode=` should not print with swap off). An
  early end before the gate is a harm signal: stop the arm after two such starts and call it worse.
- A start with a crash in the quit is read on its own (19 Nov rule), not as route harm.

## What the reach check found by itself
- **Five set, never acting on this route:** bad-alloc backstop, OOM retry, JIT reserve lend, new wait, guest-write wait.
- **Six with no proof line in the code:** lazy present, VMA block MiB, GMMU sparse, scratch release, no upload store,
  block-wait trim. Their arms can only show an effect, never prove the line ran.
- **Kernel resource MiB may not take** (set 8; the only lines show a 25 MiB manager). Worth one question to Vampinity.

## Run folders
`runM1A1`-`runM1A4` at the top of PKG: `env-control/env.txt` with the field script and the 8 lines removed (164 lines),
`script.txt` (sha1 `c4fada64155f`), `declared.json` with an `arm` block. Ready to run. B-F get folders after A's
result.

## Results

**M1A (20 Nov): worse.** All three starts crashed about 41-59 s into the load past the gate, with 1 MiB free:
- M1A1: dirty caches, read on its own.
- M1A2 and M1A3: clean.

Swap off reaches the gate with ~0.45-0.6 GB free; WF2-5 reached it with 1.0-1.2 GB (corrected 21 Nov: 1.2-2.4 GB was read from stale census lines, see "At the black" below), and recovered from the load's
bottom. The swapper carries this route's big load. Next, by the rule: split it, with the swapper ON and its tuning
lines off one at a time (they do nothing with it off). Notes in `runM1A1-3/NOTE.md`.

## Vampinity's answer (PR #27, 20 Nov 14:41) and what it changes

He agrees to family arms as a first screen, with five conditions:
1. Only for families that are one mechanism (guest swap, drain). Heap and loads: a parent with its tuning lines as
   one arm, the rest one at a time. Waits: one at a time. The guest reserve is mostly guards.
2. Split whatever moves, either way. Split by member units with his fixed table.
3. Harm that the same batch's controls don't show stops the arm and is a split. Quits are read on their own.
4. **At least 10 controls in the same batch**, interleaved, all from the same restored cache, shared across the M1
   arms. Read memory too: waits, low point, refusals.
5. A quiet arm is written per line, "screened as a family", handheld only.

He also answered the kernel resource question: the 8 MiB line acts (it logs only past ~530 s in New Game). It goes
alone in heap; on our route a quiet result reads "removed, no harm seen".

**Point 4 undoes "fresh warm controls: parked".** M1A's crashes are read against WF2-5 from 19 Nov. Under his rules
the "worse" call needs controls from the same batch. If ≥10 controls run interleaved from now, today's M1A starts and
those controls make one batch.

## M1A-S: splitting the guest swap (designed 20 Nov)

**Units, with the swapper on** (`EDEN_GUEST_SWAP=3` stays in every start; the tuning lines do nothing without it).
Read from the alpha's `guest_memory_service.inc`:

| unit | lines removed | when removed | proof line | WF2-5 reach |
|---|---|---|---|---|
| P pressure pack | `UP_PACK_PRESSURE_MS=250` (+ `_MIB=2560`, `_COLD_S=4`, read only when MS is set, and both equal to their defaults) | no timed packing passes | `EDEN_UP_PACK` pressure passes (count) | 1,631-2,240 passes, 3.5-3.9 GiB freed |
| R on refusal | `UP_PACK_ON_REFUSAL=1` | refused asks of 64 MiB+ go to reclaim instead (if it's on) | `EDEN_UP_PACK_ON_REFUSAL asked` (count) | 18-269 calls, 196-729 MiB back |
| C reclaim | `GUEST_SWAP_RECLAIM=1` | graphics can't take packed slots back | `EDEN_SWAP reclaim for graphics` (count) | 93-137 slots |
| A swap ahead | `GUEST_SWAP_AHEAD_MIB=2048` | 0: no packing ahead of need | `EDEN_SWAP_AHEAD` (on-line only: set, work not counted) | indirect |
| T cold time | `GUEST_SWAP_COLD_S=15` | 30 s, not 14 s, before a slot counts as cold | none: rides for harm only | no line |

**Five units take his 12-start table**, each unit out in 6 starts and in for 6. It's a Plackett-Burman 12, the first
five columns, balanced: every pair of units is in and out together equally often. `+` = the line is kept, `-` =
removed. The run order is fixed:

| start | P R C A T |
|---|---|
| S1 | + + - + + |
| S2 | - + + - + |
| S3 | + - + + - |
| S4 | - + - + + |
| S5 | - - + - + |
| S6 | - - - + - |
| S7 | + - - - + |
| S8 | + + - - - |
| S9 | + + + - - |
| S10 | - + + + - |
| S11 | + - + + + |
| S12 | - - - - - |

S12 is the swapper alone with no tuning. The all-on start is the control itself, so the first start of the batch is
a control: it's the smoke start, and it must show every proof line.

**Controls:** at least 10, interleaved (C, S1, C, S2 ... with the controls spread across the whole batch), all from
`warm-restore/`. They serve M1B-F too. That's 22+ starts for this batch, about 4-5 hours of console time with the
restores.

**At the black, one rule (fixed 21 Nov):** the largest free block at the black is the last `RADV_PS5_MEMORY
available_mib` printed in stderr before the script's `wait_met line=92` (the field minimap gone: the load has
started), in log order. Read it with `gbb-tools/eglog/memfree.py show RUN`, column "at the black"; for a start that
crashed in the load it reads the newest crash copy of stderr that holds the marker. Not the census: the census
prints only when something triggers it, so its last value before the black can be ~100 s old. The 20 Nov figures
for WF3 and WF4 (2,368 and 2,239) were those stale census values; the driver line says 1,030 and 1,051.

| start | at the black (MiB) | low in the load |
|---|---|---|
| WF2 / WF3 / WF4 / WF5 | 1,194 / 1,030 / 1,051 / 1,239 | 0 / 5 / 0 / 0, recovered |
| M1A1 / M1A2 / M1A3 / M1A4 | 603 / 458 / 452 / 582 | 0, crashed |
| C1 / S1 | 1,212 / 1,193 | 0, recovered |

M1A's call stands: every swapper-off start arrived with about half the controls' room (452-603 against
1,030-1,239), not a quarter, and none came back.

**What each start gives:** whether it got through the load past the gate; the largest free block at the black and the
low point; refusals; waits; field fps (stk_gate) for starts that got through.

**Decision rules (before any start):**
- A unit is **load-bearing** if its 6 out-starts crash in the load and its 6 in-starts don't, with the controls not
  crashing. Its effect on the free block at the black is the mean of its out-starts minus the mean of its in-starts.
  The table cancels the other units out.
- A crash pattern no single unit explains → a pair effect; that pair is confirmed together, 4 against 4.
- A unit whose removal does no harm and no good → "screened, no harm seen", handheld, this route, never "cleared".
  T, with no line, can only be "set in N starts, no harm seen".
- A unit whose removal is better → recorded, nothing adopted.
- Quits are read on their own.

**Prior work found (overlap search, 20 Nov):**
- `PACK_PRESSURE_MS`: parked by Vampinity on T105 (one start: it freed 410 MiB but thrashed).
- `PACK_ON_REFUSAL`: "needs retest" (T105, fired once).
- `RECLAIM=0` alone: proposed in his `first-start-p2` finding as a cold-route question, never run.
- Swap ahead: only 2048 against 12288 has been run (12288 loses the house door 3 of 3); off has never been run.
- None of the five is in `TranslationSwitches`, so the warm store loads.

## B-F redrafted (22 Nov)
The B-F rows above, and "they serve M1B-F too", are superseded by `sessions/2026-11-22/findings/M1B-F-REDRAFT.md`
(under conditions 1 and 4 and Vampinity's #33 answer of 22 Nov). The whole phase's map: `PHASE4-LEFT.html` beside it.
