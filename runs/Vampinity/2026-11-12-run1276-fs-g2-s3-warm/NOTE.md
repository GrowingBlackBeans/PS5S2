# run1276-fs-g2-s3-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v6
- **Arm:** G2 warm (fixes on, caches from starts 1 and 2)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 485 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Third start with the fixes on. It got out of the door but froze for about 25 s on the first shot of the arrival scene, then aborted at 485 s because the game's page tables could not get a 2 MiB block (pool 2 MiB).
- **Counted:** yes
