# run1408-mem173-S1-stale

Part of the 13 Nov pass and load kits: the before-play shader pass on T162 and T173, the drain A/B at the big load on T162 and T166, and five memory arms at the load on T173.

- **Kit:** mem-at-load
- **Arm:** S (stale-texture cleaner after the area change, slack-map count)
- **Build:** T173
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 241 s
- **script:** route-field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field (early versions that missed the gate, then the fourth)
- **Date:** 2026-11-13
- **Result:** Died at the load (241 s) on a failed heap request (std::bad_alloc) on the graphics thread.
- **Counted:** yes
