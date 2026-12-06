# run1281-r1-door-hog896-jit-reclaim2

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-jit
- **Arm:** R1 (reclaim: EDEN_UP_JIT_COMMIT_RECLAIM=2)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 23 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, then a stand
- **Date:** 2026-11-12
- **Result:** Aborted (SIGABRT on a CPU core) 23 s in, with the owner's abort line after one wait. The reclaim packed 100 MiB in 2 s and still could not beat the hook; 33 refusals. No gain shown.
- **Counted:** yes
