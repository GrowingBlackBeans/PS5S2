# run1668-ovc188-WL1-ht

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-wait
- **Arm:** WL (CH with the wait limit 30 s; EDEN_UP_GUEST_WRITE_WAIT_MS=30000)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 510 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 30 s limit. Ran to script end (510 s). Black at the load 154 s, 252.9 s under 1 fps. Longest wait 6901 ms (counter), none past 10 s; 1 hang report.
- **Counted:** yes
