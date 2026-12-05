# run1442-early179-H2-spare

Part of the 13 Nov load kits on T179 to T181: whether a pre-load hold, packing sooner, the whole v3.9 candidate and a wait-driven reclaim get a start through the big load.

- **Kit:** early179
- **Arm:** H2 (pre-load hold and load fixes)
- **Build:** T179
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 228 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the frozen route from the field to the area past the field, no stand before the gate
- **Date:** 2026-11-13
- **Result:** Died at 228 s, about 60 s after the hold released (after 227 ms, free memory 1,296 to 2,408 MiB), in the same wait-10-s starvation.
- **Counted:** yes
