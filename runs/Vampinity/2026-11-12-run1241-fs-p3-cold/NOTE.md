# run1241-fs-p3-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-pair
- **Arm:** P3 cold (the owner's fast settings file, which contains the pair and EDEN_NX2_FRAMES_AHEAD=1; empty caches)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 543 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** First start with the fast settings file (not a one-change arm). It ran about nine minutes and then crashed on a game CPU thread at 543 s, at about the door. The kit's own read covers it only briefly.
- **Counted:** yes
