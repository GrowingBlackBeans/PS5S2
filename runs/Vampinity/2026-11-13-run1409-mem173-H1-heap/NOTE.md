# run1409-mem173-H1-heap

Part of the 13 Nov pass and load kits: the before-play shader pass on T162 and T173, the drain A/B at the big load on T162 and T166, and five memory arms at the load on T173.

- **Kit:** mem-at-load
- **Arm:** H (idle heap arenas adopted wide)
- **Build:** T173
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 233 s
- **script:** route-field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field (early versions that missed the gate, then the fourth)
- **Date:** 2026-11-13
- **Result:** Died at the load (233 s) with a memory fault in a copy on the graphics thread, the group's one crash that was not a failed heap request.
- **Counted:** yes
