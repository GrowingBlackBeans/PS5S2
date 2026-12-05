# run2509-p4d-c01-C01-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4d
- **Arm:** C01 (control 1 of 12)
- **Build:** T186W
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** script_end, 493 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-29
- **Result:** ran to the script end with no crash, but on a store emptied at boot (0 known, 1,214 left): the restored copy held the app's own records.
- **Counted:** no (the store was emptied in place at boot (0 known, 1,214 left) after the restore from the warm-up's copy, so the kit's gate does not count it)
