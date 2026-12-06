# run1135-v1-exit-budget-verify

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-exit
- **Arm:** V1 (check mode: EDEN_UP_AREA_BUDGET=1 and EDEN_UP_AREA_BUDGET_VERIFY=1)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 217 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene. Check mode reported 0 MiB and 0 bursts different, but the check does not see bursts inside an open window, so this is not proof of agreement. 2,093 MiB deleted in 6 windows, 633 images re-made within 600 frames.
- **Counted:** yes
