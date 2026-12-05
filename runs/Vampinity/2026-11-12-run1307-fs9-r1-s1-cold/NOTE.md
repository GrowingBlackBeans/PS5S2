# run1307-fs9-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v8-v9
- **Arm:** r1 of the confirmation round (r2 settings: EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 583 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start with the wait and the rescue on. The live heap jumped by 708 MiB 2 s after the door press and the file-service thread ran out of memory (std::bad_alloc, largest free block 3 MiB) at 583 s.
- **Counted:** yes
