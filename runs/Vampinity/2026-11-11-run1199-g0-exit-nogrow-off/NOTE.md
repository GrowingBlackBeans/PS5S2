# run1199-g0-exit-nogrow-off

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-heap
- **Arm:** G0 (control: EDEN_TEST_HEAP_NO_GROW=8,120 alone, no steal)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 222 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene, no heap failure. One growth after about 100 s, so the aid refused nothing: the control had nothing that could have killed it. Median 35.9 fps.
- **Counted:** yes
