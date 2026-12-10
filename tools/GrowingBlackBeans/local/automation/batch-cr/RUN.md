# Batch CR on the runner (26 Nov 2026: frozen, folders and plan made)

Batch C's w repeated: table reserve out alone, 4 starts against 8 fresh controls (C w C C w C C w C C w C), one sitting,
about 2.5 h. Rules: `sessions/2026-11-22/findings/phase4/BATCH-CR-RULES.md`, frozen 27 Nov 04:50 UTC, sha1 9088f44c6340.
Folders `runM1CR-01..12` at PKG's top level, kit check OK. Plan `cr-01-12.json`: 12 entries, the control env identical
to L7's, each arm entry the control minus `EDEN_UP_TABLE_RESERVE=8` only, route c4fada64155f, 1200 s limits.
The kit (`batch_kit.py`) has batch CR since 26 Nov (copy before: `batch_kit.before-cr.py`); AS, B and C re-read unchanged.

## Before (desk)
- The rules pushed with the batch's branch and a D2 claim line: on the user's OK.
- The L7 control reruns are back and out of the way (they use the same console).

## On the console (the user)
- The alpha stays installed (`alpha-T186/PPSA98515`). The field save is the newest entry: after play8 it isn't.
- On the Pi, from `runner-31ace18/`, with `cr-01-12.json` and `field-to-past-field.txt` copied beside it:
      python3 auto-run-wait.py cr-01-12.json                                               # prints the plan, sends nothing
      python3 auto-run-wait.py cr-01-12.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
  `--warm-copy` every time. Add `--new-boot` if the console was rebooted since the last run.
  **27 Nov: before anything is imported, `python3 -I automation/state-check.py <result>`** (or `state-check.py` on the Pi):
  a FAST start doesn't count (`automation/batch-l7/REDO-SPLIT-FINDING.md`, `automation/reboot-test/RUN.md`).

## After (desk)
0. The copy: `du -sh` on the result folder and no 0-byte files.
1. Every start's restore and warm boot (summary.md: 12 restores, 12 "Reads as warm").
2. `python3 -I automation/batch-cr/import-run.py PKG <result folder>`
3. `batch_kit.py start PKG CR PKG <n> ~/Desktop/work/gbb-tools/stk` for 1-12. Rerun any ineligible control (log cuts
   included) and any start without the restore in a small plan of its own, before the read. Fewer than 7 eligible
   controls: rerun, or the batch is called short.
4. `batch_kit.py read PKG CR PKG ~/Desktop/work/gbb-tools/stk`. The call is on the black (rules, "The calls").
5. Reported beside it: `sessions/2026-11-24/findings/scripts/census_black.py` over the 12 folders, and this batch's
   controls at the black beside C's 12 and B's 11.
6. Pack with `pack_run.py --alpha-env alpha-T186/PPSA98515/env.txt` and the restore line (`automation/repack_common.py`;
   `repack_c.py` is the pattern), audit, PR and D2, each on the user's OK.

## 27 Nov: the run, and three controls to rerun
- `auto-20261127-070158-cr-01-12/`: 12 of 12 script done, restored, warm; `state-check.py` 0 of 12 FAST; gate met in
  all 12; the arm line only where it belongs. Imported.
- `batch_kit.py start`: **C1, C7, C8 are log cuts** (the close stalled after the script: C1 a guest abort in a socket
  poll, C7 the stuck present fence, C8 a thread dump; none before script_done). 5 eligible controls, 7 needed. First
  logs moved to `runM1CR-NN-Cn-try1/`. Rerun tonight with L7's: `automation/night-2026-11-27/RUN.md`.
- Log cuts so far: B 3 of 24, L7 3 of 30, CR 3 of 12 (all at the close).
- **Later 27 Nov: no rerun.** A cut at the close protects nothing under the whole-cache restore and changes no read
  figure (`sessions/2026-11-27/findings/CLOSE-CUTS.md`); the kit counts such a control for L7 and CR
  (`batch_kit.before-cutclose.py` is the copy before; B and C re-read byte-identical). C1, C7, C8's logs are back in
  their folders: **8 eligible controls**. The read waits only on freezing amendment 2 (points 1, 4, 5, 6 for CR).
