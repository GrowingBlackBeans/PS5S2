# run1250-g0-exit-starve-off

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-starve
- **Arm:** G0 (control, heap steal off)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** crash, 81 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Crash (bad_alloc on the graphics back thread) 81 s in, as expected for the control. First refusal 402,440 bytes, fatal second one the same size, at the pool merge step.
- **Counted:** yes
