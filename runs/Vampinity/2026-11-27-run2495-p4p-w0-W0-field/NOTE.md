# run2495-p4p-w0-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4p
- **Arm:** W0 (warm-up, GBB's control env, T186)
- **Build:** T186
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** crash, 59 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 2.39
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-27
- **Result:** crash 59 s in, before the field mark: VK_ERROR_OUT_OF_DEVICE_MEMORY on GPUBack. The app saw Available VRAM 2.39 GiB (6.00 in earlier runs); the GPU memory test (runs 2496-2497) traced it to the app's param.json category.
- **Counted:** no (never reached gameplay (crashed 59 s in); also W0 is batch D's warm-up start: by the kit's design it is never a counted start)
