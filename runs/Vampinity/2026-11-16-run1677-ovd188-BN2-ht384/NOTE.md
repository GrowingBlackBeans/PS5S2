# run1677-ovd188-BN2-ht384

One start of the 16 Nov part of the T188 test list (handheld, 1x, same save and shader store; the first part of the list is in the 14-15 Nov PR).

- **Kit:** hog-depth
- **Arm:** BN (CH + EDEN_UP_BIG_DEPTH_NO_UPLOAD=128, skips one big temporary copy at the load)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 526 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-16
- **Result:** The setting acted. Ran to script end (526 s) and came back to 14.0 fps in the last minute. Black at the load 114 s, 135.0 s under 1 fps, longest wait 9799 ms, 1 hang report.
- **Counted:** yes
