# run1680-ovd188-BN3-ht384

One start of the 16 Nov part of the T188 test list (handheld, 1x, same save and shader store; the first part of the list is in the 14-15 Nov PR).

- **Kit:** hog-depth
- **Arm:** BN (CH + EDEN_UP_BIG_DEPTH_NO_UPLOAD=128, skips one big temporary copy at the load)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 274 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-16
- **Result:** The setting acted. Crashed after 274 s on a game thread, inside the black of the load (about 66 s after the load mark): two last tries failed, the crash address lies in the memory piece of the failed one, the largest free block was 0 MiB. In the last 10 s the clean-up ran no pass; the drawing thread waited behind a lock held by the copy-back thread. 2 hang reports.
- **Counted:** yes
