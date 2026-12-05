# run1346-fs14-r2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t137-v13-v14
- **Arm:** cold with EDEN_UP_NEW_WAIT_MS=15000 (second start of the pair)
- **Build:** T137
- **store_at_boot:** no store line in the log
- **ending:** crash, 568 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-13
- **Result:** The first request waited 12 to 14 s and was served; the second ran out of what was left and the app ended about 26 s after the door press, at 568 s. A mesh build again sat on 806 to 873 MB.
- **Counted:** yes
