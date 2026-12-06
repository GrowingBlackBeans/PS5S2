# run1176-h1-tester-t126-exit

One start of a settings or memory kit: docked at 1x, on the steered exit route from the first area into the next area (or standing outside the house for the Faster CPU standing starts).

- **Kit:** tester-rescue
- **Arm:** H1 on T126 (the tester's settings, control for the rescue arm)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 232 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the steered exit route from the first area: a walk, a talk scene, a dark stretch, the area change, then about 35 s in the next area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 232 s; reached the next area. Free memory fell to 16 MiB and the census low to 0 MiB, no heap failure, seven driver out-of-memory lines; walk 21.2 fps, 38.8 after. The first boot of T126 did all the shader preparation, so this start is not order-fair.
- **Counted:** yes
