# Batch A, sitting 1 of 2 (22 Nov 2026, 20:33-23:45 EST)

**Changed 23 Nov ~00:10: the user decided to finish batch A in a second sitting on the morning of 23 Nov, under BATCH-A-AMENDMENT-1.md (sha1 a0a7f3176378). Batch A is NOT called short and NOT restarted.** Sitting 1 ended at start 14 of 24; `batch_kit.py read` then said "12 of 24 back, 5 eligible controls. HOLD", as expected mid-batch. Sitting 2: starts 15-24, then the C4 and C6 reruns; C8 checked alone first. No verdict until the batch is read.

| # | start | counts? | refusals | largest block at the black, MiB | s under 16 MiB | worst after the black, ms | load s | walk fps | shapes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | C1 | control | 3 | 1295 | 28 | 1629 | 23.9 | 19.08 | 1 |
| 2 | X1 load hold out | yes | 5 | 1270 | 44 | 7012 | 33.1 | 19.10 | 1 |
| 3 | C2 | control | 0 | 1100 | 2 | 1246 | 9.3 | 18.96 | 0 |
| 4 | Y1 heap hold out | yes | 7 | 1339 | 10 | 2486 | 20.7 | 18.88 | 1 |
| 5 | C3 | control | 4 | 1219 | 26 | 1311 | 21.4 | 19.04 | 1 |
| 6 | Z1 drain out | yes | 4 | 1130 | 38 | 1590 | 20.5 | 19.12 | 0 |
| 7 | C4 | no: logs copied before the app closed (log_cut); not a crash | 15 | 1255 | 46 | 2635 | 21.8 | 19.07 | 5 |
| 8 | Z2 drain out | yes | 50 | 956 | 92 | 9130 | 32.2 | 18.86 | 12 |
| 9 | C5 | control | 27 | 1150 | 36 | 4357 | 26.6 | 19.18 | 9 |
| 10 | Y2 heap hold out | yes | 6 | 1274 | 108 | 1399 | 18.8 | 19.03 | 1 |
| 11 | C6 | no: never ran; test-boot-once missing (`boot_skipped reason=not_armed`); console env was C6's | - | - | - | - | - | - | - |
| 12 | X2 load hold out | yes | 5 | 1309 | 44 | 2778 | 20.6 | 19.13 | 1 |
| 13 | C7 | control | 11 | 1354 | 32 | 2229 | 19.9 | 19.48 | 2 |
| 14 | X3 load hold out | yes | 3 | 1109 | 24 | 2346 | 25.7 | 18.72 | 0 |

(Correction, 23 Nov: in chat during the sitting the block column was called "black screen, ms"; it is the largest free block at the black, MiB, higher is better.)

C4's and C6's first files are in `first-try/` inside their folders. Starts 15-24 never ran.

What this is good for (priors only, not calls):
- Every start booted warm from the restored store (80,770 known, 3 own, count 4) with the settings as written. The
  restored config (16 Nov backup, alpha-control-backups/config) behaved like the morning's controls (walk 18.96-19.48).
- No crash in 14 starts, three arms included.
- The controls spread widely on memory (refusals 0-27, worst 1.2-4.4 s); one start per arm says nothing.
- Only the drain-out starts (Z1, Z2) left `mkw-vma-<pid>-9000NN.json` dumps (own pid). Nothing reads them.

Lessons for the console steps (now in BATCH-A-STEPS.md and TECHNICAL.md):
- Copy back only after the app is fully closed (PS5 home screen). In this game the quit line is
  `SetTerminateResult ... 2010-0212` + `Userspace PANIC`: normal, in every control; the close lines follow ~1 s later.
- No `test-boot-once`, no start: the app sits in its launcher. Check the game starts by itself.
- Sitting 1 managed 14 starts in 3 h 12 min (~13.7 min a start).
