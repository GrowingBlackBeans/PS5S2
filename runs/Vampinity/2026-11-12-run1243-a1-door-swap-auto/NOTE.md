# run1243-a1-door-swap-auto

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-swap
- **Arm:** A1 (EDEN_GUEST_SWAP_AHEAD_MIB=auto)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 291 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** house-door route: new game, the house, through the door into the town, then standing
- **Date:** 2026-11-12
- **Result:** Boot line showed 12288 MiB (auto), the same as the shipped number; env-trim trimmed 0 of 88 lines. Ran to script end with 0 heap failures.
- **Counted:** yes
