# run1299-f2-opening-stale-backing-fix

One new-game start of the T134 kits (docked): a switch arm or control on the house-door memory wall, or a start of the white-flash fix test.

- **Kit:** t134-flash-skip
- **Arm:** F2 (flash fix on, second start)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 279 s
- **script:** zelda-newgame-full-wait.txt
- **available_vram_gib:** 6.00
- **Route:** new-game route that skips the long opening scene, then the house
- **Date:** 2026-11-12
- **Result:** Ran to script end. 337 destroys, 0 other GPU ranges, 0 tiles, 0 verify failures; it counted 73,728 pages stale at map once (during the movies) and never again. fps 16.8, 8.9 flashes per minute.
- **Counted:** yes
