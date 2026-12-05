# run1132-w1-exit-bands-verify

One start of the T126 area-budget kit (docked): the budget switch on, off (control) or in check mode, on the pause-menu, house-door or exit route.

- **Kit:** t126-exit
- **Arm:** W1 (write-back bands check: EDEN_UP_WRITEBACK_BANDS=1 and EDEN_UP_WRITEBACK_BANDS_VERIFY=1, budget off)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 218 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene. Write-back bands with the old-way comparison; no flash change, not read for memory. Used here as an extra budget-off start: 2,360 MiB deleted, lowest largest free block 224 MiB.
- **Counted:** yes
