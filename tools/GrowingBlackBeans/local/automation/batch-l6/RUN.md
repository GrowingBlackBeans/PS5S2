# Batch L6 on the runner (26 Nov 2026: frozen, folders and plan made)

Lane 6c: the kernel resource cap out alone, 4 starts against 8 controls (C w C C w C C w C C w C), one sitting,
about 2.5 h. Rules: `sessions/2026-11-22/findings/phase4/BATCH-L6-RULES.md`, frozen 27 Nov 05:05 UTC, sha1 82e1f633cf5d.
Folders `runM1L6-01..12` at PKG's top level, kit check OK. Plan `l6-01-12.json`: 12 entries, the control env identical
to L7's, each arm entry the control minus `EDEN_KERNEL_RESOURCE_MIB=8` only, route c4fada64155f, 1200 s limits.
The kit (`batch_kit.py`) has batch L6 since 26 Nov (copy before: `batch_kit.before-l6.py`); AS, B and C re-read unchanged.

## Before (desk)
- The rules pushed with the batch's branch and a D2 claim line: on the user's OK.
- Batch CR is back and read first (the user: L6 runs in the morning after CR is read).

## On the console (the user)
- The alpha stays installed (`alpha-T186/PPSA98515`). The field save is the newest entry: after play8 it isn't.
- On the Pi, from `runner-31ace18/`, with `l6-01-12.json` and `field-to-past-field.txt` copied beside it:
      python3 auto-run-wait.py l6-01-12.json                                               # prints the plan, sends nothing
      python3 auto-run-wait.py l6-01-12.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
  `--warm-copy` every time. Add `--new-boot` if the console was rebooted since the last run.

## After (desk)
0. The copy: `du -sh` on the result folder and no 0-byte files.
1. Every start's restore and warm boot (summary.md: 12 restores, 12 "Reads as warm").
2. `python3 -I automation/batch-l6/import-run.py PKG <result folder>`
3. `batch_kit.py start PKG L6 PKG <n> ~/Desktop/work/gbb-tools/stk` for 1-12. Rerun any ineligible control (log cuts
   included) and any start without the restore in a small plan of its own, before the read. Fewer than 7 eligible
   controls: rerun, or the batch is called short.
4. `batch_kit.py read PKG L6 PKG ~/Desktop/work/gbb-tools/stk`. Quiet reads "removed, no harm seen" at best: no proof line on this route.
5. Reported beside it: the census at the black (out, heap) per start; any "pages are in use" or "of 8 MiB" line.
6. Pack with `pack_run.py --alpha-env alpha-T186/PPSA98515/env.txt` and the restore line (`automation/repack_common.py`;
   `repack_c.py` is the pattern), audit, PR and D2, each on the user's OK.
