# run1348-fsd1-b2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** door-d1
- **Arm:** b2 baseline (cold, same settings)
- **Build:** T137
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 169 s
- **script:** zelda-continue-door-stand60.d1.txt
- **available_vram_gib:** 6.00
- **Route:** Continue from a house save, out of the door at once, stand 60 s
- **Date:** 2026-11-13
- **Result:** Second baseline, same ending: the house wait timed out at 122 s. Same mesh compile peaks as run1347.
- **Counted:** no (the script timed out waiting for the house in the cold load, so it never reached the door measure; used only as a scale for compile sizes)
