# run1235-fs-watch-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t130-default
- **Arm:** D cold (default settings, empty caches)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 784 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** New Game with the whole opening watched, then the house wait
- **Date:** 2026-11-12
- **Result:** First start on empty caches. Three 4 s waits ran out (223, 233 and 242 s), then no further picture and 17 reads of an unmapped GPU address; the test was closed from outside at 784 s, no crash file.
- **Counted:** yes
