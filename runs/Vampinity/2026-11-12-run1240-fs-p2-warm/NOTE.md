# run1240-fs-p2-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-pair
- **Arm:** P2 warm (default + EDEN_GBB_TRUST_COPY=1 + EDEN_NX2_RESNAPSHOT=0, caches from the first start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 455 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** Second start with the pair. No stall and no garbled commands, about 24 fps, but std::bad_alloc in the file-service thread (largest free block 6 MiB) 1 to 2 s after the first door press, at 455 s.
- **Counted:** yes
