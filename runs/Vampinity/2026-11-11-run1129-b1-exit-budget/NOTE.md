# run1129-b1-exit-budget

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-exit
- **Arm:** B1 (budget on, EDEN_UP_AREA_BUDGET=1)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 220 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene. 18 bursts vetoed, no capped pass, 2,247 MiB deleted, lowest largest free block 70 MiB. It built 173 shader pipelines as the first start of its batch, which explains its worst frames (738 ms) and lower fps, not the budget.
- **Counted:** yes
