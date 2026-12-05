# run1410-mem173-E1-all

Part of the 13 Nov pass and load kits: the before-play shader pass on T162 and T173, the drain A/B at the big load on T162 and T166, and five memory arms at the load on T173.

- **Kit:** mem-at-load
- **Arm:** E (all levers together, conservative graphics-memory mode)
- **Build:** T173
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 200 s
- **script:** route-field-to-past-field.txt
- **available_vram_gib:** 4.00
- **Route:** the route from the field to the area past the field (early versions that missed the gate, then the fourth)
- **Date:** 2026-11-13
- **Result:** All levers together. Died at the load (200 s) on a failed heap request (std::bad_alloc) on the graphics thread, though it was the arm expected to survive.
- **Counted:** yes
