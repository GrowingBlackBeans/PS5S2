# run1249-g1-exit-starve-count

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-starve
- **Arm:** G1 (count mode: EDEN_UP_HEAP_STEAL=1)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 83 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Crash (bad_alloc on the graphics back thread) 83 s in. First refusal 402,440 bytes, then the fatal second one of the same size at the pool merge step. Steal counters showed nothing.
- **Counted:** yes
