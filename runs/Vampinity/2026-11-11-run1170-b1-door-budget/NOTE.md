# run1170-b1-door-budget

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-door6
- **Arm:** B1 (budget on, EDEN_UP_AREA_BUDGET=1)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 305 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** house-door route: new game, the house, through the door into the town, then standing
- **Date:** 2026-11-11
- **Result:** First start of its batch, booted 9 s slower and needed the save put back. 10 bursts vetoed, 2,243 MiB deleted, lowest largest free block at the load 60 MiB, at the change 17 MiB (low 4), standing block 63 MiB, standing fps 22.24, worst frame at the door press 268 ms.
- **Counted:** yes
