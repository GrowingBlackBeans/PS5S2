# run1229-f1-menu-allfixes

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-menu
- **Arm:** F1 (all crash fixes on plus the area budget)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 272 s
- **script:** zelda-field-menu-cycles-v2.txt
- **available_vram_gib:** 6.00
- **Route:** pause-menu route: six pause-menu visits at the field, each opened and closed
- **Date:** 2026-11-12
- **Result:** Six menu visits to script end. Worst frame at the closes 149, 158, 229, 235, 257, 217 ms, 3,033 images deleted (2,178 MiB), lowest largest free block 281 MiB, field about 15 fps, card mean 27.7 fps. One white flash at a visit close.
- **Counted:** yes
