# run1252-g3b-exit-starve-steal

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-starve
- **Arm:** G3b (EDEN_UP_HEAP_STEAL=3, second start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 83 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Crash 83 s in at the same step, same pattern as run1251 (first refusal 402,440 bytes, fatal second one 1,207,304 bytes).
- **Counted:** yes
