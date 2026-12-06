# run1272-fs-g1-s2-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v6
- **Arm:** G1 warm (same settings, caches from start 1)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 455 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Second start. std::bad_alloc in the file-service thread (a 744,576 byte reply buffer, pool 3 MiB) about 1 s after the door press, at 455 s.
- **Counted:** yes
