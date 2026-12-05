# run1234-fs-watch-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-default
- **Arm:** D warm (default settings, caches from the first start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 510 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** Second start on the caches run1233 made. It got through the opening and the long scene, then ran out of memory in the file-service thread (std::bad_alloc, largest free block 2 MiB) 1 to 3 s after the door press, at 510 s.
- **Counted:** yes
