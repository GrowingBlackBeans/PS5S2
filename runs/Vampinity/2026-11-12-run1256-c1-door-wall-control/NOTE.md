# run1256-c1-door-wall-control

One new-game start of the T134 kits (docked): a switch arm or control on the house-door memory wall, or a start of the white-flash fix test.

- **Kit:** t134-doorwall
- **Arm:** C1 (control, base set only)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 605 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** new-game route with the long opening played out, through the house door into the town
- **Date:** 2026-11-12
- **Result:** Ran to script end (605 s) and passed the house door with 0 new pipeline compiles at the door (33 rebuilt from disk), heap flat at 1,248 to 1,280 MiB. Largest free block fell to about 22 MiB after the door, so it is still tight.
- **Counted:** yes
