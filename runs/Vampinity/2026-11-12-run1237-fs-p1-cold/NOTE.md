# run1237-fs-p1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-default
- **Arm:** D cold (default settings, empty caches, repeat)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 788 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** Repeat first start on the same default settings. Four 4 s waits ran out (225 to 243 s); no garbled commands this time, but several GPU channels waited on semaphores that never moved. Closed from outside at 788 s.
- **Counted:** yes
