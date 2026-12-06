# run1667-ovc188-CH1-ht

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-wait
- **Arm:** CH (control: hog 512 + hitch log, wait limit 10 s; EDEN_TEST_POOL_HOG_MIB=512, EDEN_UP_HITCH_TRACE=1)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 238 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Control, wait limit 10 s, 512 MiB taken away. Crashed after 238 s inside the black of the load (about 37 s after the load mark), on the drawing thread at an address outside the game's memory. No lost wait and no last try; longest wait 4648 ms. Not a crash at the wait limit; the read marks it as possibly a third kind of crash.
- **Counted:** yes
