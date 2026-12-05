# run1213-v1-door-t128-readsync-verify

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t128-readsync
- **Arm:** V1 (read sync plus check: EDEN_UP_AHEAD_READ_SYNC=1 and EDEN_UP_AHEAD_READ_SYNC_VERIFY=1)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 128 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, fly-over, the cut, then a short stand
- **Date:** 2026-11-11
- **Result:** Clean cut: 48 against 47. Check mode: of 38,016 synced reads, 1,326 had some byte change in their page and only 3 changed the bytes actually read (two in the house load, one in the window holding the cut).
- **Counted:** yes
