# run1236-fs-watch-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-default
- **Arm:** D warm (default settings, caches from the first start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 498 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** Second start. Same ending as run1234: std::bad_alloc in the file-service thread (largest free block 3 MiB, a 480,902 byte request) just after the door press, at 498 s.
- **Counted:** yes
