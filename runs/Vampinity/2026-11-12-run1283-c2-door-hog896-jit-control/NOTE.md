# run1283-c2-door-hog896-jit-control

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-jit
- **Arm:** C2 (control, hook and hog only, second start)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 24 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, then a stand
- **Date:** 2026-11-12
- **Result:** Same abort as run1282: 33 refusals, one wait, SIGABRT on a CPU core 24 s in, largest free block 8,358 MiB at the crash.
- **Counted:** yes
