# run1134-v1-menu-budget-verify

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-menu
- **Arm:** V1 (check mode: EDEN_UP_AREA_BUDGET=1 and EDEN_UP_AREA_BUDGET_VERIFY=1)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 273 s
- **script:** zelda-field-menu-cycles-v2.txt
- **available_vram_gib:** 6.00
- **Route:** pause-menu route: six pause-menu visits at the field overlook, each opened and closed
- **Date:** 2026-11-11
- **Result:** Check mode on the menu route: 7,974 MiB deleted the old way, of which the new rule would have spared 4,252 MiB (6 bursts, about half). Late closes counted as would-open although about 1,000 images were re-made, so it overstates what the rule deletes. Worst frame at a close 404 to 482 ms, overlook 14.4 fps. Ran to script end.
- **Counted:** yes
