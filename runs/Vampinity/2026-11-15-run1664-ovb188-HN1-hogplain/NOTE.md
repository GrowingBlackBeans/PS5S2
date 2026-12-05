# run1664-ovb188-HN1-hogplain

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-trace
- **Arm:** HN (CB + EDEN_TEST_POOL_HOG_MIB=512, no hitch log)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 508 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 512 MiB taken away, no hitch log. Ran to script end (508 s) but sat at the floor: black at the load 174.9 s, 272.9 s under 1 fps, a new picture every 2 to 10 s in the last minute. Longest memory wait 7022 ms, 2 hang reports.
- **Counted:** yes
