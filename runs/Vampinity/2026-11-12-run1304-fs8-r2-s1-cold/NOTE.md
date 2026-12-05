# run1304-fs8-r2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v8-v9
- **Arm:** r2 (r1 + EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 605 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start that reached the script's end. Neither new switch acted once (no wait line, no rescue line), so it lived because no request was refused. Two door surges (+544 and +512 MiB), outside memory fell to 0 to 2 MiB twice, 4 images refused, 64 driver refusals, 6 to 11 fps for about 20 s after the door. It fails the kit's bar of no refused images.
- **Counted:** yes
