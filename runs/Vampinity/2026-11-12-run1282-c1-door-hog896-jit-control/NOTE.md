# run1282-c1-door-hog896-jit-control

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-jit
- **Arm:** C1 (control, hook and hog only)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 24 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, then a stand
- **Date:** 2026-11-12
- **Result:** The owner's code-store abort on demand: 33 refusals at the 64 MiB step, one wait, then the abort (SIGABRT on a CPU core) 24 s in. Largest free block 8,316 MiB at the crash, so the pool was not really empty.
- **Counted:** yes
