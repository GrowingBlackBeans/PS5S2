# run1649-fix190-UL1-unlocked

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-fix
- **Arm:** UL (CH + EDEN_UP_BC_DOWNLOAD_UNLOCKED=1, the fix candidate on)
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 250 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Fix on, 512 MiB taken away. Crashed after 250 s on a game thread (CPUCore_5). First stretch after the load 10001 ms with no clean-up pass, longest fault wait 10064 ms; 10 download pages brought in ahead of the lock; 10 hang-watch lines.
- **Counted:** yes
