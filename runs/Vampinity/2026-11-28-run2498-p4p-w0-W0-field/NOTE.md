# run2498-p4p-w0-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4p
- **Arm:** W0 (warm-up, GBB's control env, T186)
- **Build:** T186
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** crash, 335 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** the store was thrown away at boot (1 of 671 of the cache's own records translated differently, so everything was prepared again). Crash after 335 s, about 165 s after the field gate in the 120 s area load: SIGSEGV on VkPipelineBuilder, lowest free block 2 MiB.
- **Counted:** no (W0 is batch D's warm-up start: by the kit's design it is never a counted start; here the store was also emptied at boot (the kit's gate stopped batch D there))
