# run1670-ovc188-CH2-ht

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-wait
- **Arm:** CH (control: hog 512 + hitch log, wait limit 10 s; EDEN_TEST_POOL_HOG_MIB=512, EDEN_UP_HITCH_TRACE=1)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 521 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Control, 10 s limit. Ran to script end (521 s) and came back to normal speed by the end. Black at the load 94 s, 220.0 s under 1 fps, longest wait 6277 ms; 1 hang report.
- **Counted:** yes
