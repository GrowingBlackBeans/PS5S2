# run1286-w1-exitv2-ldsbarrier-count-warmup

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-lds
- **Arm:** W1 (shared-memory barrier, count mode: EDEN_UP_LDS_BARRIER_ALL=2), first boot
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 238 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** minimap-steered exit route v2 from the first area to the next-area scene (talk step made more robust)
- **Date:** 2026-11-12
- **Result:** Named a warm-up in the plan, but the read used it as the count for boot 1: 8 programs with a store then load and no barrier between (1,886 to 5,933 instructions). Ran to script end at about 26.2 fps.
- **Counted:** yes
