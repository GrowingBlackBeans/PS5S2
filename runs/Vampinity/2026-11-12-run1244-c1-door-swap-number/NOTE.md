# run1244-c1-door-swap-number

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-swap
- **Arm:** C1 (control, EDEN_GUEST_SWAP_AHEAD_MIB set to the shipped number)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 290 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** house-door route: new game, the house, through the door into the town, then standing
- **Date:** 2026-11-12
- **Result:** The shipped number resolved to 12288 MiB. Ran to script end with 0 heap failures; the env differs from run1243 only in that line.
- **Counted:** yes
