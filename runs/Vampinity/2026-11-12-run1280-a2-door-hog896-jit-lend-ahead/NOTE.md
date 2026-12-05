# run1280-a2-door-hog896-jit-lend-ahead

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-jit
- **Arm:** A2 (lend plus map-ahead, second start)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 98 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, then a stand
- **Date:** 2026-11-12
- **Result:** Crashed at 98 s with a bad_alloc on the file thread (heap exhausted, largest free block 0 MiB), not the code-store abort. The hook never refused anything. Two starts cannot say whether map-ahead's held memory caused it.
- **Counted:** yes
