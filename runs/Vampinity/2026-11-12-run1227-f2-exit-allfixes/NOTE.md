# run1227-f2-exit-allfixes

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-exit
- **Arm:** F2 (all crash fixes on, second start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 217 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Reached the next-area scene, no crash. Town stretch 15.6 to 18 fps, the way out 28 to 33 fps, 59 ms of pipeline builds, 8 pipelines reused by the unread-handle fix, lowest largest free block 62 MiB (64 MiB at the area change), 2 full-screen dark dips.
- **Counted:** yes
