# run2503-w0r-W0-field

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** w0r
- **Arm:** W0 without EDEN_UP_HEAP_HOLD_REFILL_MIB=96 (the refill off)
- **Build:** T186
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** freeze, 374 s
- **script:** field-to-past-field.txt
- **available_vram_gib:** 6.00
- **Route:** GBB's field script (field-to-past-field)
- **Date:** 2026-11-28
- **Result:** no crash: the spare was taken whole, so the heap fault could not happen. One graphics pipeline build on the GPU thread took 35.4 s while memory was full; the runner stops a start whose game waits 30 s, so it ended as a freeze at 374 s (the game came back at 378.7 s). The kit's rule: TRADE.
- **Counted:** yes
