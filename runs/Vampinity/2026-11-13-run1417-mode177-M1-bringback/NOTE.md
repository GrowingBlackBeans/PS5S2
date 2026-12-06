# run1417-mode177-M1-bringback

Part of the 13 Nov load kits on T175 and T177: whether the load fixes get a start through the big load, plus a boot A/B and a frame-rate test in the area past the field.

- **Kit:** mode177
- **Arm:** M1 (read-through mode 2)
- **Build:** T177
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 225 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the frozen route from the field to the area past the field, no stand before the gate
- **Date:** 2026-11-13
- **Result:** Aborted 18 s into the load (225 s): a 2 MiB table page could not be backed with memory, right after mode 2 had taken 304 pool blocks and 37 fault-reserve blocks to bring pieces back.
- **Counted:** yes
