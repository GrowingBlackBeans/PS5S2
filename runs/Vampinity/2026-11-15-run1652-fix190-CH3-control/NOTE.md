# run1652-fix190-CH3-control

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-fix
- **Arm:** CH (control: CB + EDEN_UP_HITCH_TRACE=1 + EDEN_TEST_POOL_HOG_MIB=512), fix off
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 375 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 512 MiB taken away. Crashed after 375 s on a game thread (CPUCore_5). Longest fault wait 10058 ms; 46 hang-watch lines, 2 lock reports in a row with the copy-back thread holding the lock; longest landing 9153 ms.
- **Counted:** yes
