# run1136-v1-door-budget-verify

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-door
- **Arm:** V1 (check mode: EDEN_UP_AREA_BUDGET=1 and EDEN_UP_AREA_BUDGET_VERIFY=1)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 295 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** house-door route: new game, the house, through the door into the town, then standing
- **Date:** 2026-11-11
- **Result:** Reached the standing view. Check mode reported 0 MiB and 0 bursts different, but the house window stayed open through the door press, so there was nothing to compare. Only 785 MiB deleted (control 2,419), lowest largest free block 44 MiB (low 22).
- **Counted:** yes
