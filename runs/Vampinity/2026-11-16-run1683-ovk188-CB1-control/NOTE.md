# run1683-ovk188-CB1-control

One start of the 16 Nov part of the T188 test list (handheld, 1x, same save and shader store; the first part of the list is in the 14-15 Nov PR).

- **Kit:** hog-heap
- **Arm:** CB (control: the owner's play settings plus two test lines, nothing taken away)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 526 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-16
- **Result:** Nothing taken away. Ran to script end (526 s), no crash. Black at the load 52 s, 26.4 s under 1 fps, longest memory wait 5835 ms (counter), 13.8 fps in the last minute. The heap's "given back" reads 0 in every log line.
- **Counted:** yes
