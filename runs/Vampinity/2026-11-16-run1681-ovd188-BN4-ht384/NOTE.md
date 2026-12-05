# run1681-ovd188-BN4-ht384

One start of the 16 Nov part of the T188 test list (handheld, 1x, same save and shader store; the first part of the list is in the 14-15 Nov PR).

- **Kit:** hog-depth
- **Arm:** BN (CH + EDEN_UP_BIG_DEPTH_NO_UPLOAD=128, skips one big temporary copy at the load)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 344 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-16
- **Result:** The setting acted. Crashed after 344 s on a game thread in the area after the load (about 148 s after the load mark): one last try failed after 10 s in which the clean-up ran 100 passes and the largest free block stayed at 1 MiB. Black at the load 77 s.
- **Counted:** yes
