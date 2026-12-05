# run1792-l191dp2-DP4-load

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-dp-row
- **Arm:** DP4 (CB + EDEN_UP_DRAIN_TO_POOL=1, fourth in a row = DP after DP)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 516 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-17
- **Result:** Nothing taken away. Ran to script end (516 s), no crash, no hang report. Black at the load 24.4 s, 9.1 s under 2 fps, longest memory wait 2.8 s, 13 block waits, 13.9 fps after the load. In the short walk after the load: worst frame 0.27 s, 16 flashes.
- **Counted:** yes
