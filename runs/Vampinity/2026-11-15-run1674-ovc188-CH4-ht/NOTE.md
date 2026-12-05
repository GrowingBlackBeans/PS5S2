# run1674-ovc188-CH4-ht

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-wait
- **Arm:** CH (control: hog 512 + hitch log, wait limit 10 s; EDEN_TEST_POOL_HOG_MIB=512, EDEN_UP_HITCH_TRACE=1)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 329 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Control, 10 s limit. Crashed after 329 s: the app stopped itself after a 7.9 MiB graphics buffer was refused twice (out of device memory), on the drawing thread. No lost wait and no last try; longest wait 5833 ms by the counter. Black at the load 66 s.
- **Counted:** yes
