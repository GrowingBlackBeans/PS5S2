# run1497-memroom184-RT1-readthrough

One start of the T184 kits of 14 Nov (handheld, 1x, reclaim base): the twelve-start load round, the memory-room round, or the guard-early flash round.

- **Kit:** mem-room
- **Arm:** RT (read-through: EDEN_UP_GPU_READ_THROUGH=2, EDEN_UP_FAULT_RESERVE=1)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 496 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through. The graphics thread never waited; longest wait 3.8 s on a JIT thread. Black screen 29.4 s, 9.9 s under 1 fps, 10.6 fps in the area after the field (about 4 under the control).
- **Counted:** yes
