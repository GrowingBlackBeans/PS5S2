# run1273-fs-g1-s3-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v6
- **Arm:** G1 warm (same settings, caches from starts 1 and 2)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 523 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Third start: the only one of the six to get through. It opened the door, played the arrival scene outside and stood until the script ended. Memory stayed tight (pool 0 to 3 MiB near the door, 14 driver refusals) but it recovered each time and the heap's live memory stayed flat at about 810 MiB.
- **Counted:** yes
