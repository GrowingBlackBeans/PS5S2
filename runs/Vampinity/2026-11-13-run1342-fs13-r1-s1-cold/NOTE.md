# run1342-fs13-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t137-v13-v14
- **Arm:** cold (EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_BIG_STACKS=1 + EDEN_UP_BUILD_BURST_LOG=1, measuring lines only)
- **Build:** T137
- **store_at_boot:** no store line in the log
- **ending:** crash, 547 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-13
- **Result:** First start with the call-stack measuring on. Both surges were traced to single mesh pipeline builds inside the graphics driver's own shader compiler (up to about 870 MB each). The file-service thread then waited 2 s for a 902,912 byte buffer, gave up (81 refusals) and ended the app at 547 s, about 12 s after the door press.
- **Counted:** yes
