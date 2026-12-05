# run1323-fs11-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v10-v11
- **Arm:** r1 of the confirmation round (r1 settings: EDEN_UP_IR_FREE=1 + EDEN_UP_IR_FREE_RUNTIME=1, two builders), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 557 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start. Door surges +544 and +480 MiB, then a game CPU thread hit an unmapped page (SIGSEGV) about 22 s after the door press, at 557 s.
- **Counted:** yes
