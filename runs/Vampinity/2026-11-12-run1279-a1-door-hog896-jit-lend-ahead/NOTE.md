# run1279-a1-door-hog896-jit-lend-ahead

One start of the T132 kits (docked): the code-store crash test on the house-door walk, or a check or count start on the exit route.

- **Kit:** t132-jit
- **Arm:** A1 (lend plus map-ahead: EDEN_UP_JIT_LEND_UNDER_FLOOR=2 and EDEN_UP_JIT_COMMIT_AHEAD=2)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 123 s
- **script:** zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** short house-door route: the house, through the door into the town, then a stand
- **Date:** 2026-11-12
- **Result:** Ran to script end, but 0 refusals and 0 lent. Map-ahead took every step early (18 steps, up to 96 MiB mapped but not yet written), then the start stalled from about 102 s of app time.
- **Counted:** no (The start stalled for 13 s at about 2 fps, and map-ahead mapped every step early so the hook never refused anything; it could not test the lend.)
