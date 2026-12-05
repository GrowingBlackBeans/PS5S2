# run1195-s1-exit-counts

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-counts
- **Arm:** S1 (count modes EDEN_UP_STALE_BACKING_FIX_VERIFY=1 and EDEN_UP_ASTC_PENDING_STATS=1), exit route
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 229 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-11
- **Result:** Walked the exit route to the next-area scene. 868 destroy calls, each released only its own device range: 0 other GPU ranges, 0 GPU-only tiles, 0 stale heap pages, 0 verify failures. Decode counters: 1,549 decodes, 19 cap waits, 51 ms of waiting, with one window peaking at 733 MiB while the cap was off.
- **Counted:** yes
