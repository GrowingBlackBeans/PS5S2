# run1225-f1-exit-allfixes

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-exit
- **Arm:** F1 (all crash fixes on)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 226 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Reached the next-area scene, no crash. 912 shader pipelines were prepared at boot (the others 0 to 30), so its clock ran about 6 s behind. Town stretch 15 to 18 fps, the way out 30 to 31 fps, 39 ms of pipeline builds on the drawing thread, lowest largest free block 62 MiB, 3 full-screen dark dips. The heap steal and the memory wait printed only start lines.
- **Counted:** yes
