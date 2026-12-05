# run1662-ovm188-DP3-menu

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-menu
- **Arm:** DP3 (CB + EDEN_UP_DRAIN_TO_POOL=1, drain to pool)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 590 s
- **script:** route-indoor-crash2-fallback-menu.DRAFT.txt
- **available_vram_gib:** 6.00
- **Route:** the pause-menu route: six pause-menu cycles, no walking
- **Date:** 2026-11-15
- **Result:** Pause-menu route, nothing taken away. Ran to script end (590 s), no crash. Black at the load 27.5 s; 0 s under 1 fps after the load mark; longest memory wait 3179 ms (the app's own counter).
- **Counted:** yes
