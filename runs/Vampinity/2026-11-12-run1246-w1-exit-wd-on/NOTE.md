# run1246-w1-exit-wd-on

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-ported
- **Arm:** W1 (three ported fixes on: EDEN_UP_ASTC_SCAN_CHUNKS=1, EDEN_UP_JIT_SITE_SHARDS=1, EDEN_UP_NEW_WAIT_MS=2000)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 221 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Script stopped at the same steering point as run1226, no crash. Not a result for the fixes.
- **Counted:** no (The script stopped at the talk step in front of the exit (steering timed out), so the walk did not reach the area change.)
