# run1666-ovb188-HH2-hogtrace

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-trace
- **Arm:** HH (CB + EDEN_UP_HITCH_TRACE=1 + EDEN_TEST_POOL_HOG_MIB=512)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 509 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Hitch log on, 512 MiB taken away. Ran to script end (509 s), at the floor in the last minute. Black at the load 202.5 s, 265.2 s under 1 fps, longest memory wait 5714 ms, 4 hang reports.
- **Counted:** yes
