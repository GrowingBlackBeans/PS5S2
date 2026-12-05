# run2041-t200-dock-1-KS1-load

Part of the keep-block kit of 19 Nov: the T200 build (docked, v4.0) with controls, keep, spare and heap-fix arms, then T199's entry and idle-submit starts.

- **Kit:** t200
- **Arm:** KS (K + spare + heap fix: EDEN_UP_LOST_SPARE_MS=9500, EDEN_UP_W_HEAP_RESERVE_FIX=1)
- **Build:** T200
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 524 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-19
- **Result:** Keep + spare + fix start. Ended at the script end (524 s), no lost wait. The stall after the load never ended: 1.3 fps in the 420-480 s minute and 0.6 fps in the next. It had the highest count of refused ordinary memory asks (56250). The long exit memory wait was also seen.
- **Counted:** yes
