# run1499-memroom184-RTH1-both

One start of the T184 kits of 14 Nov (handheld, 1x, reclaim base): the twelve-start load round, the memory-room round, or the guard-early flash round.

- **Kit:** mem-room
- **Arm:** RTH (both: EDEN_UP_GPU_READ_THROUGH=2, EDEN_UP_FAULT_RESERVE=1, EDEN_HEAP_LARGE_MIB=2)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 514 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through. No graphics-thread wait, longest wait 0.08 s, black screen 22.3 s, 9.8 fps afterwards (about 5 under the control). A 2.4 s frame outside the load, so it fails the freeze line.
- **Counted:** yes
