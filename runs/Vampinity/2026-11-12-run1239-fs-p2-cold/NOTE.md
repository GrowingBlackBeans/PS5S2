# run1239-fs-p2-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-pair
- **Arm:** P2 cold (default + EDEN_GBB_TRUST_COPY=1 + EDEN_NX2_RESNAPSHOT=0, empty caches)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 521 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** First start with the switch pair. It got through the first-3D-scene stall (about 25 to 30 s of almost no picture, 0 garbled commands) and played the long scene at about 20 fps, then crashed on a game CPU thread at 521 s, about 16 s after control and before the door. The second read puts it down to game memory that had been packed away and found no free block within 2 s.
- **Counted:** yes
