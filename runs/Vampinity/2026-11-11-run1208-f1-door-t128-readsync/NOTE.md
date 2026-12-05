# run1208-f1-door-t128-readsync

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t128-readsync
- **Arm:** F1 (read sync on, EDEN_UP_AHEAD_READ_SYNC=1)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 125 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, fly-over, the cut, then a short stand
- **Date:** 2026-11-11
- **Result:** Clean cut: 46 against 46, fade-in over about 0.2 s. 37,214 synced reads (1.16 ms on average, 67.9 a frame), 0 timeouts. About 20% slower than the controls after the door.
- **Counted:** yes
