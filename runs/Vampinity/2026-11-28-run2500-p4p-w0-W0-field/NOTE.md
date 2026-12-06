# run2500-p4p-w0-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4p
- **Arm:** W0 (warm-up, GBB's control env, T186)
- **Build:** T186
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** crash, 404 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** store kept (78,758 known, 0 left). Crash after 404 s at the same point as run2498: the identical SIGSEGV on VkPipelineBuilder, lowest free block 2 MiB, builders still running.
- **Counted:** no (W0 is batch D's warm-up start: by the kit's design it is never a counted start)
