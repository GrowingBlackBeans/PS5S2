# run1339-fs12-r2-s3-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** untagged-v12
- **Arm:** s3 'translation only' (warm caches + EDEN_UP_PIPELINE_COLD=1 + EDEN_UP_SHADER_PREP=0)
- **Build:** untagged (12 Nov build)
- **store_at_boot:** no store line in the log
- **ending:** script_end, 524 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Script end at 524 s. No door wave at all (heap pieces flat at 1,120 MiB), no refusals, door fps 14 to 17. Points away from the emulator's own shader translation as the source of the wave.
- **Counted:** yes
