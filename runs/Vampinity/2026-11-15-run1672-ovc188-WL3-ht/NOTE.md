# run1672-ovc188-WL3-ht

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-wait
- **Arm:** WL (CH with the wait limit 30 s; EDEN_UP_GUEST_WRITE_WAIT_MS=30000)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 532 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 30 s limit. Ran to script end (532 s) and came back (4.3, 8.3, 7.3 and 6.1 fps on its last four fps lines). Black at the load 105 s. Two waits past 10 s (10.2 s and 12.0 s by the counter, the longest 11987 ms) that ended with a block; 2 hang reports.
- **Counted:** yes
