# run1271-fs-g1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v6
- **Arm:** G1 cold (pair EDEN_GBB_TRUST_COPY=1 + EDEN_NX2_RESNAPSHOT=0 + EDEN_UP_MEM_CENSUS=1, empty caches)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 513 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Control first start. Past the black screen (three 4 s waits, 0 fps for about 15 s, no garbled commands), then a game CPU thread write was refused with the pool at 0 MiB: crash at 513 s, about 10 s after control in the house. The emulator heap held about 1.4 GiB of empty pages.
- **Counted:** yes
