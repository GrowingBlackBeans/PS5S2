# Phase 4, batch I1: three log-only instruments on the control, the rules

FROZEN: 2026-12-01 14:40 UTC (1 Dec, morning local), before start 1 and before any folder was made. Don't edit:
the hash is in every header. The draft before is `BATCH-I1-RULES.draft-1dec.md`.

Phase 4's exception allows tests that only measure, as one-line changes from the control. Three instruments the primer
asks for are already in the installed alpha, print nothing until switched on, and are log-only by their own source
comments (read 1 Dec in the rebuilt alpha tree). This batch turns each on alone, to collect what it prints and to check
that turning it on doesn't move the six numbers. Gaps list: `drafts/phase6-measurement-gaps.md` (lane 6F).

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), whole cache
restored before every start (the runner's `--warm-copy`). 18 starts: 6 controls and 4 of each of 3 arms, in this order:
`C p l s C s l p C C p l s C s l p C`. Every arm has the same mean place (8.5); no more than three arm starts come in a
row. About 3.4 h at L4B's 11.3 minutes a start; it fits beside L6 (12 starts) in one night of about 5.7 h, each
batch's starts kept in its own frozen order. Batch B's amendments 2 and 3 apply.

## The arms (each one line ADDED to the control)
| arm | line added | prints | what it settles | cost, by its source |
|---|---|---|---|---|
| p | `EDEN_UP_CPU_PAIR_PROBE=1` | `EDEN_UP_CPU_PAIR_PROBE cpus=… aborted=…` and one `EDEN_UP_CPU_PAIRS cpu=N rt_ns=…` per CPU, once at start, in **heap.log** (the app's stdout) | which CPUs share a CCX (siblings tens of ns, one CCX ~100, across a few hundred), so whether placement puts the front (CPU 6) and the back (CPU 8) on one CCX (primer ch. 08) | once at boot, tens of ms |
| l | `EDEN_UP_LISTWAIT_STATS=1` | `EDEN_UP_LISTWAIT_STATS …` every 10 s, eden_log: the reader (front) by state, list entries through the copy path, the recorder out of work | where the front's field-walk time goes: working, stopped for the recorder, blocked on the chip in list copy reads, idle (the 12.5 ms wait, primer ch. 04) | log only, plus one deferred marker around each list entry read from a copy and one fence refresh before each blocking copy wait |
| s | `EDEN_UP_GPU_PASS_TIME=1` (misnamed: no pass timing in the alpha) | `nx2:vi2 last 600 presents shape: …` (frame times in 16.7 ms bins) and `… game speed …`, eden_log; `EDEN_UP_LOAD_CENSUS …` per 10 s | the game's own speed (in-game against wall seconds) on the field walk and after the black; frame times by bin (a hitch measure); what the game loads at the black (phase 6, 6d and 6e) | one flag test per present, a guest read per present, a lock per load event |

**Not here:** `EDEN_SAMPLE_THREADS=GPUBack` (needs the alpha's symbols; asked on #7) and per-pass GPU time (not in the
alpha). The game-speed reading needs the game's dynamic-fps routine (on in the control), so it can't measure L4B's h.

**Proof** (the kit's `ADD` and `MARK`, 1 Dec). Each arm's own line must print in each of its starts and in no other
start: p's `EDEN_UP_CPU_PAIR_PROBE cpus=` in heap.log; l's `EDEN_UP_LISTWAIT_STATS reader in` and s's `nx2:vi2 last
600 presents shape:` in eden_log. A start that fails either doesn't count. On 1 Dec none of the three lines was in any
of our runs on disk, nor in any GHB run's env except Vampinity's run993 (p, packed without its heap log).

## What counts
As L7W: a start, a control (including L7 amendment 2's cut at the close), the state rule (FAST doesn't count and is
rerun at the end; the runner stops at the first one), and the reruns. Read against this batch's eligible controls
only. **Fewer than 5 eligible controls: rerun controls.** A hang stops the runner; the rest is planned from the next
number; a hang in an arm is "moved: harm the controls don't show". **If the night ends early:** after start 9 every arm
has 2 starts and there are 3 controls; the rest runs the next night in the same order, and the read waits for all 18.

## Numbers
As L7W: survival read apart; six tested (graphics refusals to script_end, largest block at the black, seconds under
16 MiB, worst frame after the black, load length, field-walk fps; scorer 10); distinct failed shapes beside the tries.

## The calls
- **The cost check, per arm:** the six numbers against this batch's controls, two-sided permutation, moved at p < 0.01.
  With 4 against 6 the smallest p is 1/210, about 0.005, so only a clean separation can show. **Moved:** that
  instrument's readings carry the move as a caveat, and it isn't turned on where fps or memory are compared.
  **Quiet:** "no cost seen" (not "no cost": 4 against 6 is coarse).
- **The readings** are reported, not tested, by `automation/batch-i1/instruments.py` (self-tested on lines built from
  the source's format strings): p's CPU round-trip table, its groups, and the front-back pair's kind; l's ms per second
  by state on the field walk and the copy path's entries; s's game speed on the walk and after the black, the frame
  bins, and the load census after the black. Each start is read alone; the read gives the four starts side by side.
- **A reading counts** only from a start that counts. If an instrument prints in fewer than 4 starts of its arm, its
  reading is "hold".
- **Stop:** two crashes in an arm end that arm.

## Expected, written before any start (inferred, not measured)
- p: siblings at tens of ns; if the numbering is the natural one, CPUs 0-7 on one CCX and 8-12 on the other, so the
  front (6) and back (8) across CCXs (primer ch. 08's open question). Quiet on cost.
- l: on the field walk the front blocked on the chip about 12.5 ms a frame (Vampinity's 15 Nov finding on T186). Quiet
  on cost, or a small fps move from the extra markers.
- s: game speed under 1.0 on the field walk (the game slows under about 20 fps instead of dropping frames); most frames
  in the 50-83 ms bins on the walk. Quiet on cost.

## What this can and can't see
It measures the instruments, not a change to the control: nothing is adopted or removed. It speaks for the gate load
on this route, handheld, from a fresh start. The pair probe reads one moment at boot; the CCX map may differ in
another firmware.
