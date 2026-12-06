# run1337-fs12-r2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** untagged-v12
- **Arm:** s1 cold control of the wave test (r1 settings + EDEN_UP_BUILD_BURST_LOG=1 + EDEN_UP_DRIVER_BUILD_LOG=1 + EDEN_UP_IR_FREE_LOG=1, all log-only; empty caches)
- **Build:** untagged (12 Nov build)
- **store_at_boot:** no store line in the log
- **ending:** script_end, 606 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold control. Script end at 606 s with both surges (+576 and +544 MiB, 1,088 MiB in all); 30 of 43 driver builds at the door took over 10 ms.
- **Counted:** yes
