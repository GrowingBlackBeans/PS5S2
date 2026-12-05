# run2504-w0f-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** w0f
- **Arm:** W0 + EDEN_UP_W_HEAP_RESERVE_FIX=1 (entry gate, try A)
- **Build:** T186W
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** script_end, 563 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** ran to the script end (563 s), no crash; store kept (78,758/0). The heap spare served 2 growths and left a piece (run2500's crash state and one step past it); area load 124 s.
- **Counted:** yes
