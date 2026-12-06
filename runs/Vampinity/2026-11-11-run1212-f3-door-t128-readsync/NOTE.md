# run1212-f3-door-t128-readsync

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t128-readsync
- **Arm:** F3 (read sync on, EDEN_UP_AHEAD_READ_SYNC=1)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 128 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, fly-over, the cut, then a short stand
- **Date:** 2026-11-11
- **Result:** Clean cut: 47 against 47, normal contrast from the first lit frame. 36,141 synced reads (1.18 ms on average), 0 timeouts. About 20% slower than the controls.
- **Counted:** yes
