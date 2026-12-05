# run1230-c1-menu-allfixes-control

One start of the T130 crash-fix kits (docked): the fixes on or off on the exit route or the pause-menu route, or one of the smaller T130 tests.

- **Kit:** t130-fixes-menu
- **Arm:** C1 (control, fixes off)
- **Build:** T130
- **store_at_boot:** no store line in the log
- **ending:** script_end, 271 s
- **script:** zelda-field-menu-cycles-v2.txt
- **available_vram_gib:** 6.00
- **Route:** pause-menu route: six pause-menu visits at the field, each opened and closed
- **Date:** 2026-11-12
- **Result:** Six menu visits to script end. Worst frame at the closes 335, 426, 393, 370, 373, 450 ms, each close rebuilt 937 to 1,079 images, 8,692 images (8,408 MiB) deleted, lowest largest free block 267 MiB, field about 15 fps.
- **Counted:** yes
