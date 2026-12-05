# run2506-w0f-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** w0f
- **Arm:** W0 + EDEN_UP_W_HEAP_RESERVE_FIX=1 (entry gate, try C)
- **Build:** T186W
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** script_end, 570 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** ran to the script end (570 s), no crash; store kept. The heap spare served 0 growths, so the crash state was not reached.
- **Counted:** no (clean, but the spare served 0 growths in this start, so the entry rule could not count it)
