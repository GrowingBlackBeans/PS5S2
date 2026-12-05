# run1231-f2-menu-allfixes

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-menu
- **Arm:** F2 (all crash fixes on plus the area budget, second start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 264 s
- **script:** zelda-field-menu-cycles-v2.txt
- **available_vram_gib:** 6.00
- **Route:** pause-menu route: six pause-menu visits at the field, each opened and closed
- **Date:** 2026-11-12
- **Result:** Six menu visits to script end. Worst frame at the closes 131, 126, 184, 199, 454, 219 ms: the 454 ms is visit 5, where the budget had run down to 16 and then 12 MiB and 1,067 images were rebuilt. 3,283 images (2,590 MiB) deleted, lowest largest free block 285 MiB.
- **Counted:** yes
