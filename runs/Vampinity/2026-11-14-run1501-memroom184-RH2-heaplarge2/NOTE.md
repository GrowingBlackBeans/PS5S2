# run1501-memroom184-RH2-heaplarge2

One start of the T184 kits of 14 Nov (handheld, 1x, reclaim base): the twelve-start load round, the memory-room round, or the guard-early flash round.

- **Kit:** mem-room
- **Arm:** RH (heap large blocks: EDEN_HEAP_LARGE_MIB=2)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** crash, 215 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Crashed 215 s in, shortly after the load, with the out-of-device-memory stop on the graphics worker. The black screen ran to the end of the app. A result, counted.
- **Counted:** yes
