# run1317-fs10-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v10-v11
- **Arm:** r1 (r2 settings + EDEN_UP_IR_FREE=1 + EDEN_UP_IR_FREE_RUNTIME=1), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 632 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start, script end at 632 s. Door surges +544 and +448 MiB as before; 214 heap requests were served by the rescue; 6 of 23 outside memory checks at 16 MiB or less, 12 driver refusals, first-scene black 82 s. Both IR_FREE lines printed only during the first scene, nothing at the door.
- **Counted:** yes
