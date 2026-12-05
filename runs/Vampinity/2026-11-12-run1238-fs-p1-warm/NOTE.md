# run1238-fs-p1-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-default
- **Arm:** D warm (default settings, caches from the first start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 514 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** Second start on the caches run1237 left. Ran out of graphics memory (VK_ERROR_OUT_OF_DEVICE_MEMORY on the graphics back thread) at the house door, at 514 s.
- **Counted:** yes
