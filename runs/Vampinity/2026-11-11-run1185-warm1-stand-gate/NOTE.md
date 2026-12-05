# run1185-warm1-stand-gate

One start of a standing gate: docked at 1x, standing still outside the house, every new switch off, both live arms identical.

- **Kit:** gate-t129
- **Arm:** W (warm-up start; both live arms identical)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 308 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** the door-wait route: a start in the house, the door, a short scene, then standing still outside the house in the first area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 308 s. Standing mean 22.49 fps, p99 77.2 ms, worst frame 88 ms. None of the new T128/T129 switches was on.
- **Counted:** no (warm-up start of the gate (a new build's prepared shader stores are cold); the gate does not count it)
