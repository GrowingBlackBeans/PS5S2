# run1228-c2-exit-allfixes-control

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-exit
- **Arm:** C2 (control, fixes off, second start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 214 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Reached the next-area scene, the only valid control of the batch. Town stretch 15.7 to 18 fps, the way out 29 to 34 fps, 409 ms of pipeline builds in 2 hitch windows (0.2 s lost), lowest largest free block 80 MiB at the area change, no dark dips.
- **Counted:** yes
