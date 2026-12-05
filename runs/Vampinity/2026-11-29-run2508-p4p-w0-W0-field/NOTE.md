# run2508-p4p-w0-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4p
- **Arm:** W0 (warm-up, GBB's control env + EDEN_UP_W_HEAP_RESERVE_FIX=1, T186W)
- **Build:** T186W
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** script_end, 578 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-29
- **Result:** W0 passed: store kept (78,758 known, 0 left), no crash; area load 158.9 s, worst frame 28.1 s, field 12.9 fps.
- **Counted:** no (W0 is batch D's warm-up start: by the kit's design it is never a counted start)
