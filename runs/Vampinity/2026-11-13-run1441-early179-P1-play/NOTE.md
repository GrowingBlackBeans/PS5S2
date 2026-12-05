# run1441-early179-P1-play

Part of the 13 Nov load kits on T179 to T181: whether a pre-load hold, packing sooner, the whole v3.9 candidate and a wait-driven reclaim get a start through the big load.

- **Kit:** early179
- **Arm:** P1 (play candidate lines)
- **Build:** T179
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 236 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the frozen route from the field to the area past the field, no stand before the gate
- **Date:** 2026-11-13
- **Result:** Died at 236 s with a memory fault, in the starvation where a thread waits 10 s for one 2 MiB block and loses.
- **Counted:** yes
