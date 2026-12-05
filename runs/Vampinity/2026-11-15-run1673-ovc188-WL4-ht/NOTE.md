# run1673-ovc188-WL4-ht

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-wait
- **Arm:** WL (CH with the wait limit 30 s; EDEN_UP_GUEST_WRITE_WAIT_MS=30000)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 511 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 30 s limit. Ran to script end (511 s) but never got above 1 fps after the long waits: 0.0 to 0.1 fps to the end. Black at the load 101 s. Ten waits of 10 to 17 s (7 in the log, 3 more by the counter, the longest 16733 ms) all ended with a block; none reached 30 s; 6 hang reports.
- **Counted:** yes
