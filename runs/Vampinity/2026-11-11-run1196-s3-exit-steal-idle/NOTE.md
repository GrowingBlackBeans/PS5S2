# run1196-s3-exit-steal-idle

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-heap
- **Arm:** S3 (steal mode 3 without the test aid, EDEN_UP_HEAP_STEAL=3)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 225 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Reached the next-area scene, no heap failure. The heap grew once after about 100 s, so the steal never triggered. Median 35.3 fps; the slowest of the batch on the card (27.7 fps, worst frame 258 ms), very likely the hour and not the switch.
- **Counted:** yes
