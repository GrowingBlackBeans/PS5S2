# run1654-fix190-UL4-unlocked

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-fix
- **Arm:** UL (CH + EDEN_UP_BC_DOWNLOAD_UNLOCKED=1, the fix candidate on)
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 512 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Fix on, 512 MiB taken away. Ran to script end (512 s) but at the floor for most of it (209.0 s under 1 fps, 4.0 fps in the stay, 0.3 fps after). Longest fault wait 4105 ms (a named wait of 6693 ms); 73 pages brought in ahead of the lock.
- **Counted:** yes
