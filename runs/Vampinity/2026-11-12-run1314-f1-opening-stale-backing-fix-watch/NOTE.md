# run1314-f1-opening-stale-backing-fix-watch

One new-game start of the T134 kits (docked): a switch arm or control on the house-door memory wall, or a start of the white-flash fix test.

- **Kit:** t134-flash-watch
- **Arm:** F1 (flash fix on: EDEN_UP_STALE_BACKING_FIX=1 and EDEN_UP_STALE_BACKING_FIX_VERIFY=1)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 607 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** new-game route with the long opening played out, through the house door into the town
- **Date:** 2026-11-12
- **Result:** Ran to script end. Cut 80 to 117 to 87: no wash. Fix counts: 1,246 destroys, 0 other GPU ranges, 0 tiles, 0 stale pages, 0 verify failures. No speckle. fps median 30.7.
- **Counted:** yes
