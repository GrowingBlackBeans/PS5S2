# run1251-g3-exit-starve-steal

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-starve
- **Arm:** G3 (EDEN_UP_HEAP_STEAL=3)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 81 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Crash 81 s in at the same step. First refusal 402,440 bytes; the fatal second one was a different, larger request (1,207,304 bytes), which hints the steal served the request that killed the others, but no counter shows it.
- **Counted:** yes
