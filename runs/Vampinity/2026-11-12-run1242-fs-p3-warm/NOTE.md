# run1242-fs-p3-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-pair
- **Arm:** P3 warm (the owner's fast settings file, caches from the first start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 456 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** Second start with the fast settings file. std::bad_alloc in the file-service thread at 456 s, the same kind of ending as the default warm starts.
- **Counted:** yes
