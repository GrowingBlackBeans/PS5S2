# run2499-p4p-w0-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** p4p
- **Arm:** W0 (warm-up, GBB's control env, T186)
- **Build:** T186
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** script_end, 497 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** the store was thrown away at boot, as in run2498. Ran to the script end (497 s) with no crash: it passed the same area-load point at 1 MiB free with the shader builders idle.
- **Counted:** no (W0 is batch D's warm-up start: by the kit's design it is never a counted start; here the store was also emptied at boot (the kit's gate stopped batch D there))
