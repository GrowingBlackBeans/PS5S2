# run1163-h2-tester-wait-exit

One start of a settings or memory kit: docked at 1x, on the steered exit route from the first area into the next area (or standing outside the house for the Faster CPU standing starts).

- **Kit:** tester-env
- **Arm:** H2 (the tester's settings plus the heap wait and skip-stale-uploads lines)
- **Build:** T120
- **store_at_boot:** no store line in the log
- **ending:** script_end, 219 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the steered exit route from the first area: a walk, a talk scene, a dark stretch, the area change, then about 35 s in the next area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 219 s; reached the next area. Lowest free block 1 MiB (6 moments at 20 MiB or less); the heap wait fired once (a builder waited 20 ms and got memory); 11 failed 40 MiB direct allocations in the first area with no heap failure after them; walk 22.2 fps, 38.2 after the change.
- **Counted:** yes
