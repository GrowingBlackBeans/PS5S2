# run1345-fs14-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t137-v13-v14
- **Arm:** cold with EDEN_UP_NEW_WAIT_MS=15000 (the v13 settings otherwise)
- **Build:** T137
- **store_at_boot:** no store line in the log
- **ending:** crash, 557 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-13
- **Result:** The 15 s wait was served once (about 6 to 8 s), but the same thread asked again straight away and had only the rest of the 15 s; std::bad_alloc about 24 s after the door press, at 557 s. A mesh build held 806 to 873 MB and never finished.
- **Counted:** yes
