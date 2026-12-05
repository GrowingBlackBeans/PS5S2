# run1395-drain-repro-D1

Part of the 13 Nov pass and load kits: the before-play shader pass on T162 and T173, the drain A/B at the big load on T162 and T166, and five memory arms at the load on T173.

- **Kit:** drain-repro
- **Arm:** D1 (drain on)
- **Build:** T166
- **store_at_boot:** prep_5093ab9e reused (33659)
- **ending:** crash, 207 s
- **script:** route-field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field (early versions that missed the gate, then the fourth)
- **Date:** 2026-11-13
- **Result:** Route version 3. Reached the load; the drain freed 1,268 MiB once, and about 7 s later the app stopped on a failed memory request (std::bad_alloc) on the graphics thread at 207 s. Build T166.
- **Counted:** yes
