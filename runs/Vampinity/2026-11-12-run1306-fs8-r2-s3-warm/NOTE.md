# run1306-fs8-r2-s3-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v8-v9
- **Arm:** r2 (r1 + EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), warm
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 528 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Warm start, script end. No door wave, 24.4 fps outside, worst frame 387 ms.
- **Counted:** yes
