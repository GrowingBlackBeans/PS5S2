# Batch L7 on the runner (25 Nov 2026: frozen, pushed, folders and plan made)

**Done 25 Nov:** batch B read quiet, so L7 is frozen as drafted, 19:01 UTC (sha1 f79d40a9ebd4), pushed on
`growingblackbeans/batch-l7-rules` (af23f96); 28 folders at PKG's top level, kit check OK; `l7-01-28.json` written here.
No D2 claim yet. **25 Nov evening: runs tonight, after batch C (read, PR #49) and before play8 (moved to the morning).**
Checked 25 Nov: the plan rebuilds byte-identical, the control env is batch C's, the rules' sha1 is still f79d40a9ebd4.

Lane 7's re-opened lines: w the JIT set, x preload all pipelines, y code-memory reserve 256, z IR free. 28 starts
(12 controls, 4 of each arm), about 6 h on the runner. Rules: `sessions/2026-11-22/findings/phase4/BATCH-L7-RULES.md`
(frozen). Decisions: `sessions/2026-11-25/findings/LANE7-DECISIONS.md`.

## Before (desk, in this order, each on the user's OK where it goes public)
1. Batch B read. If B's reserve floor arm moved, re-read L7's y against that before freezing (same reserve family).
2. Freeze the rules: replace the DRAFT line with the UTC time, push them with the batch's branch, D2 claim line.
3. Make the folders at PKG's top level, then check them:
       python3 -I sessions/2026-11-22/findings/phase4/batch_kit.py make PKG L7 PKG
4. The runner plan, all 28 in one run:
       python3 -I automation/batch-l7/make-plan.py PKG 1 28        # writes l7-01-28.json + field-to-past-field.txt
   (dry run 25 Nov in the scratchpad: 28 folders OK, each arm drops only its own lines, 170 env lines in a control.)

## On the console (the user)
- The alpha back: `alpha-T186/PPSA98515` over the app (a186-gbb3 is for play only). Field save the newest entry.
- On the Pi, from `runner-31ace18/`, with the plan and route copied beside it:
      python3 auto-run-wait.py l7-01-28.json                                               # prints the plan, sends nothing
      python3 auto-run-wait.py l7-01-28.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
  **`--warm-copy` every time.** Without it no start counts (batch B's start 1, 25 Nov).

## After
0. The copy: `du -sh` on the result folder (batch C's was 60 MB) and no 0-byte files, before anything else.
1. Check every start for the restore (`warm.log`, `warm-note.json`) before anything is imported.
2. `python3 -I automation/batch-l7/import-run.py PKG <result folder>`
3. `batch_kit.py start PKG L7 PKG <n> ~/Desktop/work/gbb-tools/stk` for each start, then
   `batch_kit.py read PKG L7 PKG ~/Desktop/work/gbb-tools/stk`.
4. **Before the read, rerun what doesn't count** (PR 48's review: batch B's C5 was a log cut and wasn't rerun). Any
   control that isn't eligible (`end_kind log_cut` included) or start without the restore: one runner plan with just
   those starts, `--warm-copy`, the same night or the next sitting, before `read`.
5. Pack with `pack_run.py --alpha-env alpha-T186/PPSA98515/env.txt` (else `control_eligible` reads false), each NOTE.md
   with its restore line and its VMA dump count (`automation/repack_common.py` does both; `repack_c.py` beside it is the pattern).

## 26 Nov: the first sitting stopped at start 6 (freeze)
- Runner result `auto-20261125-232919-l7-01-28/` (local only: it holds the console's address). 6 starts, all six with the
  whole-cache restore and the warm boot (80770 / 80770 / 3 own / count 4); 1-5 script done.
- **Start 6, runM1L7-06-Z1: FREEZE** at 197 s. The back thread is stuck at "present: submitting the copy to the swapchain"
  from about 159 s, GPU idle (tick 95081 = last submitted), no crash file; the script's gate STEER timed out at 182 s
  because frames had stopped. Free block 1,293 MiB at 151 s: not memory. Then the console stopped answering. First
  freeze on the alpha in our runner starts; none of our filed runs logs this hang watch.
- By the frozen rules (hang: plan from the next number, the hung start rerun at the end):
  `l7-07-28-then-06.json` = the frozen plan's entries 7-28 then 6, checked identical to `l7-01-28.json`'s.
  Run with `--new-boot` after a reboot. Z1's first files stay in the result folder; import its rerun from the new
  result only (import-run.py refuses a folder that already has a stderr.log).
- **The z proof line is wrong** (found 26 Nov, before any read): the 6 `EDEN_UP_IR_FREE ... freed` lines say
  "GPU thread", so they are IR_FREE_RUNTIME's (`IrFreeMode(compiled_later)`, vk_pipeline_cache.cpp:526-531), which stays
  on in z. All six starts show the same 6 lines, Z1 included. Corrected the same day: the warm boot does build a little
  (Total Pipeline Count 4, probes 3) on the builders at 3-4 s, which is what EDEN_UP_IR_FREE acts on, but none holds
  32 MiB, so it prints nothing either way. Draft amendment: `sessions/2026-11-26/findings/BATCH-L7-AMENDMENT-1.md`.

## 27 Nov: the second sitting, and the controls to rerun
- Amendment 1 frozen 27 Nov 03:58 UTC (sha1 2e82c4f1c87f, `sessions/2026-11-26/findings/BATCH-L7-AMENDMENT-1.md`), after
  the second sitting ran and before any of its files were opened. Kit edited to match (copy before:
  `batch_kit.before-l7a1.py`); batches B and C re-read byte-identical.
- Second sitting `auto-20261126-100237-l7-07-28-then-06/`: 23 of 23 script done, warm, restored; no crash, no freeze,
  no VMA dump. Z1's rerun is clean. Imported: sitting 2 whole, sitting 1's starts 1-5 (Z1's frozen try stays in the
  first result folder, to be packed as `runM1L7-06-Z1-freeze1`).
- `batch_kit.py start`: all 28 complete, settings as written. **Two controls log_cut, not eligible: C2 (start 4) and
  C6 (start 14).** 10 eligible, the minimum. Rerun both before the read: `l7-rerun-04-14.json` (entries 4 and 14 of
  the frozen plan). Before importing the rerun, move each folder's first logs to `runM1L7-NN-Cn-try1/` (import-run.py
  refuses a folder with a stderr.log).

## 27 Nov, night: the second sitting ran the wrong env (all 23 starts)
- Every start of `auto-20261126-100237` booted `script=field-to-past-field.txt`, not the runner's
  `auto-run-runM1L7-NN.txt`: the app read another env.txt, not the one the runner wrote. The runner noted it on all 23
  ("env.txt lines the app did not report"); the notes were read as harmless at the time. The first sitting and the
  23:28 reruns booted the runner's script, as they should.
- Proven for y: Y2-Y4 show `target 128` (the control's value); unset, the target is 256 (`ReserveBlocks`,
  guest_memory_service.inc:149), which Y1 shows. w, x and z print nothing of their own, so it can't be seen for them.
- So the 23 don't count. Their logs are set aside in `runM1L7-NN-*-wrongenv/`. The read of 27 Nov is void
  (`sessions/2026-11-26/findings/batch-l7-read-VOID-wrong-env.txt`). Counted now: C1, W1, X1, Y1, and the C2 and C6
  reruns. To run again: `l7-07-28-then-06.json` as it is (entries 7-28, then 6).
- Guard added to every batch's import (`import-run.py`, copies before: `import-run.before-bootcheck.py`): a start
  whose process booted a different script than its env names is refused. Tested on Y2 (refused) and C2's rerun
  (imported).
- Cause (the user, 27 Nov): between the sittings the app folder was swapped to a186-gbb3 for runPlay8 and back; the
  PS5 kept running the original folder, whose env.txt the runner never wrote to (waveydude's heads-up, 25 Nov).
  Correction posted: D2 discussioncomment-19941680.
- Redo plan: `l7-redo-sitting2.json`, 22 starts = the frozen plan's entries 7-28 without 14 (C6 has a good rerun),
  then 6 (Z1). About 4.3 h. Same `--warm-copy`. After it, the guard checks every start at import.

## Tonight (27 Nov): the redo
1. Reboot the PS5 fully (not just the app), jailbreak, load ftpsrv and websrv. The alpha stays installed.
2. Copy to the Pi's `runner-31ace18/`: the patched `automation/runner-31ace18/auto-run.py` (stops at a start that
   didn't take its env), `l7-redo-sitting2.json` and `field-to-past-field.txt`.
3. `python3 auto-run-wait.py l7-redo-sitting2.json` (prints only), then
   `python3 auto-run-wait.py l7-redo-sitting2.json --warm-copy ~/ghb-runs/warm-copies/ws2 --new-boot --go`
4. If it stops with "THE APP DID NOT TAKE THIS env.txt": reboot again, then a plan from that start on.

## 27 Nov, day: what counts, and the rest tonight
- The redo's 8 normal starts imported (`import-run.py ... runM1L7-22-C10 ... runM1L7-06-Z1`, the new name list): all
  warm, settings as written; C10, C11, C12 eligible. Counted now: C1, C2, C6, C10, C11, C12 (6 eligible controls),
  W1 W4, X1 X4, Y1 Y4, Z1 Z4.
- The 14 FAST starts (7-13, 15-21) were not imported (the import now refuses FAST itself); their logs stay in the
  redo's result folder. Rerun tonight after CR's three: `automation/night-2026-11-27/RUN.md`.
- Later: tonight's plan is L7's 14 only (`night-l7-14.json`); CR needs no rerun. A cut at the close now counts for a
  control (amendment 2, point 6), so a log cut tonight doesn't cost a control.
