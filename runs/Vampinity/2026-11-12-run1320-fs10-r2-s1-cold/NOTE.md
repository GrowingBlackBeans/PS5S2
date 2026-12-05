# run1320-fs10-r2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v10-v11
- **Arm:** r2 (r1 + EDEN_NX2_PIPELINE_WORKERS=1: one builder), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 641 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start, script end at 641 s. Surges +640 and +608 MiB, 1 image refused, 14 driver refusals, a 3.2 s picture freeze at the area change, first-scene black 82 s; outside memory median 124 MiB.
- **Counted:** yes
