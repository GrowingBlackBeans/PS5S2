# run1200-g3b-exit-nogrow-steal

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-heap
- **Arm:** G3b (EDEN_TEST_HEAP_NO_GROW=8,120 plus EDEN_UP_HEAP_STEAL=3, second start)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 224 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene, no heap failure. One growth after about 100 s, nothing refused, the steal never ran. Median 38.3 fps.
- **Counted:** yes
