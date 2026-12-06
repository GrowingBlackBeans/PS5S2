# run1177-h3-tester-rescue-t126-exit

One start of a settings or memory kit: docked at 1x, on the steered exit route from the first area into the next area (or standing outside the house for the Faster CPU standing starts).

- **Kit:** tester-rescue
- **Arm:** H3 on T126 (the tester's settings plus the heap rescue)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 219 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the steered exit route from the first area: a walk, a talk scene, a dark stretch, the area change, then about 35 s in the next area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 219 s; reached the next area. The rescue switch was read but never ran (no request of 4 MiB or less was refused); one refused 37.8 MiB request (the cache save, skipped). Free memory fell to 1 MiB; walk 21.8 fps, 38.8 after.
- **Counted:** yes
