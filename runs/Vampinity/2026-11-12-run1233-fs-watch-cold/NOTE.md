# run1233-fs-watch-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-default
- **Arm:** D cold (default settings, empty caches)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 246 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** First start on empty caches. The picture stalled after the opening, the emulator gave up waiting three times (4 s each), then read garbled draw commands (one draw type of 3734, where only 0 to 14 exist) and crashed on the graphics back thread at 246 s.
- **Counted:** yes
