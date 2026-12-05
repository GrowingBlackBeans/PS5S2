# run1338-fs12-r2-s2-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** untagged-v12
- **Arm:** s2 'driver only' (warm caches + EDEN_UP_PIPELINE_COLD=1 + RADV_DEBUG=nocache)
- **Build:** untagged (12 Nov build)
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 315 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Meant to show the wave with real driver compiles and no translation. The boot took 92 s, the game then ran at about 1 fps on a black screen and the script stopped at its first wait. No door, no measure.
- **Counted:** no (never reached the house or the door; the kit's own read calls it invalid for the test and says to rerun it)
