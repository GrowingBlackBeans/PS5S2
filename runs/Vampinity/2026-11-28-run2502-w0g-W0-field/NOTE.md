# run2502-w0g-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** w0g
- **Arm:** W0 with EDEN_PIPELINE_MEMORY_GATE_MS=30000 (was 2000)
- **Build:** T186
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** crash, 403 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** store kept (78,758 known, 0 left). The app printed 'waiting at most 10000 ms'. Crash after 403 s: the identical SIGSEGV on VkPipelineBuilder as runs 2498 and 2500; a 44 s stall.
- **Counted:** no (the change under test did not act: the app caps the gate wait at 10 s, so the kit's gate read NOT SHOWN and stopped after this start)
