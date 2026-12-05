# run2047-t200-dock-2-KS3-load

Part of the keep-block kit of 19 Nov: the T200 build (docked, v4.0) with controls, keep, spare and heap-fix arms, then T199's entry and idle-submit starts.

- **Kit:** t200
- **Arm:** KS (K + spare + heap fix: EDEN_UP_LOST_SPARE_MS=9500, EDEN_UP_W_HEAP_RESERVE_FIX=1)
- **Build:** T200
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 525 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-19
- **Result:** Keep + spare + fix start. Ended at the script end (525 s). The spare gave 32 MiB once at 372.6 s inside the stall; three waits then ended with a block about 0.5 s before the 10 s limit. No lost wait. Back to 12 fps 220 s after the load. One give is no evidence for or against the spare.
- **Counted:** yes
