# run1655-fix190-CH4-control

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-fix
- **Arm:** CH (control: CB + EDEN_UP_HITCH_TRACE=1 + EDEN_TEST_POOL_HOG_MIB=512), fix off
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 524 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 512 MiB taken away. Ran to script end (524 s) but at the floor (217.5 s under 1 fps, black at the load 116.5 s). Longest fault wait 6407 ms; 2 lock reports with the copy-back thread holding the lock; longest landing 5936 ms.
- **Counted:** yes
