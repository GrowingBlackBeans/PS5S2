# run1809-l195a-RW1-load

One start of the T195 kits (handheld, route from the field through the big load to the area past the field): a control or one or two test switches.

- **Kit:** t195-arms
- **Arm:** RW1 (rearm wake: EDEN_UP_L2052_REARM_WAKE=1, wake a waiting thread at once)
- **Build:** T195
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 516 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk, the big load, then a stand in the area past the field
- **Date:** 2026-11-17
- **Result:** The switch gave 67 extra wakes, all before the field, then none. Field 19.48 fps, after the load 13.28 fps; black at the load 50.5 s, the longest of the batch. Script end after 516 s.
- **Counted:** yes
