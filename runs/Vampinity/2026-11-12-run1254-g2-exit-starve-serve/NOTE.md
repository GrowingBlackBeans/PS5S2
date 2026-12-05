# run1254-g2-exit-starve-serve

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-starve
- **Arm:** G2 (EDEN_UP_HEAP_STEAL=2)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 82 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Crash 82 s in at the same step; both refusals 402,440 bytes, so mode 2 did not rescue the fatal request.
- **Counted:** yes
