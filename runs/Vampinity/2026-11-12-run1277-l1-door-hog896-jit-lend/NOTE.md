# run1277-l1-door-hog896-jit-lend

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-jit
- **Arm:** L1 (lend from reserve: EDEN_UP_JIT_LEND_UNDER_FLOOR=2)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 145 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, then a stand
- **Date:** 2026-11-12
- **Result:** Cold boot. The hook refused 8 blocks at the 32 MiB step; 8 asked, 8 lent (16 MiB), reserve fewest 25 blocks, no wait, no abort, ran to script end. Slow because of the memory hog: 8.3 fps, 11 refused images, 64 driver out-of-memory lines.
- **Counted:** yes
