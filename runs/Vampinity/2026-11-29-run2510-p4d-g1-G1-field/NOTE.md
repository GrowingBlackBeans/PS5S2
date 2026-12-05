# run2510-p4d-g1-G1-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4d
- **Arm:** G1 (control without EDEN_UP_GUEST_WRITE_WAIT_MS=10000)
- **Build:** T186W
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** script_end, 527 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-29
- **Result:** ran to the script end with no crash, but on a store emptied at boot (0 known, 1,214 left), the same as C01; the kit's gate stopped batch D after it.
- **Counted:** no (the store was emptied in place at boot (0 known, 1,214 left), the second time in a row, so the kit's gate stopped batch D)
