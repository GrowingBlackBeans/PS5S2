# run1298-f1-opening-stale-backing-fix

One new-game start of the T134 kits (docked): a switch arm or control on the house-door memory wall, or a start of the white-flash fix test.

- **Kit:** t134-flash-skip
- **Arm:** F1 (flash fix on: EDEN_UP_STALE_BACKING_FIX=1 and EDEN_UP_STALE_BACKING_FIX_VERIFY=1)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 280 s
- **script:** zelda-newgame-full-wait.txt
- **available_vram_gib:** 6.00
- **Route:** new-game route that skips the long opening scene, then the house
- **Date:** 2026-11-12
- **Result:** Ran to script end. 343 destroys, 0 other GPU ranges, 0 tiles, 0 stale pages, 0 verify failures. fps 16.9, 18.2 flashes per minute (small patches), nothing about the wash visible in the recording.
- **Counted:** yes
