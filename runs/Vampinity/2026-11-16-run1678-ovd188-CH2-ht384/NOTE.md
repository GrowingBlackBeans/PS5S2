# run1678-ovd188-CH2-ht384

One start of the 16 Nov part of the T188 test list (handheld, 1x, same save and shader store; the first part of the list is in the 14-15 Nov PR).

- **Kit:** hog-depth
- **Arm:** CH (control: hog 384 + hitch log, wait limit 10 s; EDEN_TEST_POOL_HOG_MIB=384, EDEN_UP_HITCH_TRACE=1)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 510 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-16
- **Result:** Ran to script end (510 s) and came back to 14.0 fps in the last minute. Black at the load 88 s, 120.9 s under 1 fps, longest wait 9755 ms, 1 hang report.
- **Counted:** yes
