# run1194-s1-door-counts

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-counts
- **Arm:** S1 (count modes EDEN_UP_STALE_BACKING_FIX_VERIFY=1 and EDEN_UP_ASTC_PENDING_STATS=1), house-door walk
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 175 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** house-door route: new game, the house, through the door into the town, then standing
- **Date:** 2026-11-11
- **Result:** Script stopped at the first-hint wait after about 130 s of app time. Only the save load was counted: 21 decodes, 11 MiB, 0 other GPU ranges. No freeze, hang or crash; the door load was not measured.
- **Counted:** no (The batch put back the save for the exit route, so the wait for the first hint in the house never matched and the script stopped before the walk. The game itself ran healthy (about 31 fps).)
