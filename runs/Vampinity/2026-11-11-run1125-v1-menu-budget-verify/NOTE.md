# run1125-v1-menu-budget-verify

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-menu
- **Arm:** V1 (check switch alone, EDEN_UP_AREA_BUDGET_VERIFY=1, budget off)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 264 s
- **script:** zelda-field-menu-cycles-v2.txt
- **available_vram_gib:** 6.00
- **Route:** pause-menu route: six pause-menu visits at the field overlook, each opened and closed
- **Date:** 2026-11-11
- **Result:** Ran without the budget switch, so the check mode did nothing and printed no budget line: in effect a second control. 8,026 images (7,126 MiB) deleted after the hearts, worst frame at a close 364 to 464 ms, lowest largest free block 255 MiB. Ran to script end.
- **Counted:** yes
