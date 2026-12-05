# run1284-w1-exitv2-textrim-check-warmup

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-textrim
- **Arm:** W1 (texture trim, check mode: EDEN_UP_TEX_TRIM_2D=1 and EDEN_UP_TEX_TRIM_2D_CHECK=1), warm-up
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 236 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route v2 from the first area to the next-area scene (talk step made more robust)
- **Date:** 2026-11-12
- **Result:** Ran to script end. Peak the trim would have held 240 MiB, 113 MiB at the end, largest texture side 6144; census peak 517 MiB.
- **Counted:** no (Warm-up start, not counted by the kit.)
