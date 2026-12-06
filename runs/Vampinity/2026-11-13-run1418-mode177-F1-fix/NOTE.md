# run1418-mode177-F1-fix

Part of the 13 Nov load kits on T175 and T177: whether the load fixes get a start through the big load, plus a boot A/B and a frame-rate test in the area past the field.

- **Kit:** mode177
- **Arm:** F1 (fix arm, read-through mode 1)
- **Build:** T177
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 233 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the frozen route from the field to the area past the field, no stand before the gate
- **Date:** 2026-11-13
- **Result:** Died at 233 s with a memory fault on a game CPU thread; the fault reserve had kept the last two blocks for GPU threads that never needed them.
- **Counted:** yes
