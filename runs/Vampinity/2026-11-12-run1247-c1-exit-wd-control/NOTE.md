# run1247-c1-exit-wd-control

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-ported
- **Arm:** C1 (control, fixes off)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 217 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Script stopped at the same steering point as run1226, no crash. The control of this batch, so the batch has no comparable control walk.
- **Counted:** no (The script stopped at the talk step in front of the exit (steering timed out), so the walk did not reach the area change.)
