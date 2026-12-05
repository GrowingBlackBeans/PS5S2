# run1326-fs11-r2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v10-v11
- **Arm:** r2 of the confirmation round (r1 settings), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 535 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start. A +576 MiB wave (live heap +1,015 MiB) and std::bad_alloc in the file-service thread about 4 s after the door press, at 535 s.
- **Counted:** yes
