# run1370-bl-fs-r1-B1b

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** boot-fs
- **Arm:** B1b (control + EDEN_UP_DECODE_KEPT_LEVELS=2, EDEN_UP_WRITEBACK_BANDS=1, EDEN_UP_RADV_OOM_LEND=16, EDEN_UP_SKIP_STALE_UPLOADS=1, EDEN_PIPELINE_MEMORY_GATE_WORKERS=1, EDEN_UP_HEAP_RESCUE=1, EDEN_UP_PACK_ON_REFUSAL=1, EDEN_UP_AHEAD_READ_SYNC_AUTO=1)
- **Build:** untagged (13 Nov build c)
- **store_at_boot:** no store line in the log
- **ending:** script_end, 545 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-13
- **Result:** Script end at 545 s. About 300 MiB more free in the opening (one start); no better at the low point outside the house.
- **Counted:** yes
