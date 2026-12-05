# run1232-c2-menu-allfixes-control

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-menu
- **Arm:** C2 (control, fixes off, second start)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 267 s
- **script:** zelda-field-menu-cycles-v2.txt
- **available_vram_gib:** 6.00
- **Route:** pause-menu route: six pause-menu visits at the field, each opened and closed
- **Date:** 2026-11-12
- **Result:** Six menu visits to script end. Worst frame at the closes 361, 316, 447, 468, 433, 445 ms, each close rebuilt 896 to 1,032 images, 8,393 images (7,726 MiB) deleted, lowest largest free block 231 MiB (during the first menu visit).
- **Counted:** yes
