# run1347-fsd1-b1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** door-d1
- **Arm:** b1 baseline (cold; EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_BIG_STACKS=1 + EDEN_UP_BUILD_BURST_LOG=1)
- **Build:** T137
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 169 s
- **script:** zelda-continue-door-stand60.d1.txt
- **available_vram_gib:** 6.00
- **Route:** Continue from a house save, out of the door at once, stand 60 s
- **Date:** 2026-11-13
- **Result:** Short route from a house save, cold. The script's 60 s house wait timed out (the cold house load took longer), so it never got to the door. The largest mesh compile peaked at about 909 MB, the baseline for the fix kit.
- **Counted:** no (the script timed out waiting for the house in the cold load, so it never reached the door measure; used only as a scale for compile sizes)
