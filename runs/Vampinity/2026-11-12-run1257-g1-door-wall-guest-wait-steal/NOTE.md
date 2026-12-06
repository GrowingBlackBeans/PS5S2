# run1257-g1-door-wall-guest-wait-steal

One new-game start of the T134 kits (docked): a switch arm or control on the house-door memory wall, or a start of the white-flash fix test.

- **Kit:** t134-doorwall
- **Arm:** G1 (guest-write wait 10 s plus heap steal: EDEN_UP_GUEST_WRITE_WAIT_MS=10000 and EDEN_UP_HEAP_STEAL=3)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 609 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** new-game route with the long opening played out, through the house door into the town
- **Date:** 2026-11-12
- **Result:** Ran to script end (609 s) and passed the door with 0 new compiles. The guest-write wait never fired (0 of 0 of 0) and the steal printed a mode line and no count, so neither was tested; the control passes too.
- **Counted:** yes
