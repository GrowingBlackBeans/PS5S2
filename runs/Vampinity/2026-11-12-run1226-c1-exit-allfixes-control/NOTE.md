# run1226-c1-exit-allfixes-control

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-exit
- **Arm:** C1 (control, fixes off)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 220 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route from the first area to the next-area scene
- **Date:** 2026-11-12
- **Result:** Script stopped about 172 s of app time in, in front of the exit, with no crash and about 33 fps to the end. Its town part is usable only loosely: 291 ms of pipeline builds, lowest largest free block 78 MiB. Says nothing about the area change.
- **Counted:** no (The script mistook a short flicker of the hearts for the talk starting and stopped pressing, so the walk never got out of the town stretch (a script miss, not an emulator fault).)
