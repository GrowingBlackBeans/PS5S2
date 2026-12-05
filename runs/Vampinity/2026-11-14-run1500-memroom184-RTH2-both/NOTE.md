# run1500-memroom184-RTH2-both

One start of the T184 kits of 14 Nov (handheld, 1x, reclaim base): the twelve-start load round, the memory-room round, or the guard-early flash round.

- **Kit:** mem-room
- **Arm:** RTH (both: EDEN_UP_GPU_READ_THROUGH=2, EDEN_UP_FAULT_RESERVE=1, EDEN_HEAP_LARGE_MIB=2)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 496 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through. No graphics-thread wait, longest wait 2.3 s, black screen 28.2 s, 7.8 s under 1 fps, 8.4 fps afterwards (about 6 under the control). Meets every line of the gate.
- **Counted:** yes
