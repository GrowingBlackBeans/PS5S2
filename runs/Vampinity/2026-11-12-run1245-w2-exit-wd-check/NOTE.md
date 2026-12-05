# run1245-w2-exit-wd-check

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-ported
- **Arm:** W2 (check modes: EDEN_UP_ASTC_SCAN_CHUNKS=2 and EDEN_UP_JIT_SITE_SHARDS=2)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 217 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Reached the next-area scene. The scan in 16 KiB pieces matched the old answer 1,363 of 1,363 times (0 differ); the jump-site table was counted. Nothing changes in behaviour in these modes.
- **Counted:** yes
