# run1197-g1-exit-nogrow-count

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-heap
- **Arm:** G1 (EDEN_TEST_HEAP_NO_GROW=8,120 plus EDEN_UP_HEAP_STEAL=1)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 224 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene, no heap failure. The heap grew twice after about 100 s, so the aid (8th growth) refused nothing and the steal never ran. Median 37.9 fps.
- **Counted:** yes
