# run1287-b1-exitv2-ldsbarrier-count

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-lds
- **Arm:** B1 (shared-memory barrier, count mode: EDEN_UP_LDS_BARRIER_ALL=2), second boot
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 221 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route v2 from the first area to the next-area scene (talk step made more robust)
- **Date:** 2026-11-12
- **Result:** The same 8 programs again (same sizes and addresses), 0 new, so they are probably lowered at every boot. Ran to script end at about 26.9 fps. Not retired: 8 is not 0.
- **Counted:** yes
