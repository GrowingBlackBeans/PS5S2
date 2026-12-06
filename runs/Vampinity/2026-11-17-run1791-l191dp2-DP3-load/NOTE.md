# run1791-l191dp2-DP3-load

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-dp-row
- **Arm:** DP3 (CB + EDEN_UP_DRAIN_TO_POOL=1)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 514 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-17
- **Result:** Nothing taken away. Ran to script end (514 s), no crash, no hang report. Black at the load 34.8 s, 20.4 s under 2 fps, longest memory wait 4.9 s, 66 block waits, 13.7 fps after the load. In the short walk after the load: worst frame 0.46 s, 12 flashes. The weakest DP start seen so far (above every earlier DP start on black); the next start was good again, so it is one bad start, not a slide.
- **Counted:** yes
