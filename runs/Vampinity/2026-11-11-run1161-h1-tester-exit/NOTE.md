# run1161-h1-tester-exit

One start of a settings or memory kit: docked at 1x, on the steered exit route from the first area into the next area (or standing outside the house for the Faster CPU standing starts).

- **Kit:** tester-env
- **Arm:** H1 (the outside tester's settings, plus our census and pipeline-list lines)
- **Build:** T120
- **store_at_boot:** no store line in the log
- **ending:** script_end, 227 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the steered exit route from the first area: a walk, a talk scene, a dark stretch, the area change, then about 35 s in the next area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 227 s; reached the next area. Largest free block fell to 0 MiB (9 moments at 20 MiB or less) and recovered; six driver out-of-memory lines (two served after 65 MiB of cold memory was pushed out); walk 21.3 fps, 36.5 after the change; 23,027 images deleted against 10,763 in the everyday start.
- **Counted:** yes
