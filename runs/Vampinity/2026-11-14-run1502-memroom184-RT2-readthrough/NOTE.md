# run1502-memroom184-RT2-readthrough

One start of the T184 kits of 14 Nov (handheld, 1x, reclaim base): the twelve-start load round, the memory-room round, or the guard-early flash round.

- **Kit:** mem-room
- **Arm:** RT (read-through: EDEN_UP_GPU_READ_THROUGH=2, EDEN_UP_FAULT_RESERVE=1)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 515 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through. No graphics-thread wait, longest wait 0.08 s, black screen 21.4 s, 5.4 s under 1 fps, 10.9 fps afterwards (about 3.7 under the control). Meets every line of the gate.
- **Counted:** yes
