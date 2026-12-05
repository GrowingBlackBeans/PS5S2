# run1646-prove190-CH2-names

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-names
- **Arm:** CH (CB + EDEN_UP_HITCH_TRACE=1 + EDEN_TEST_POOL_HOG_MIB=512), fix off
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 509 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 512 MiB taken away. Ran to script end (509 s) but at the floor (242.6 s under 1 fps, black at the load 126.8 s). The copy-back thread had 6 long waits, all ending with a block; longest landing 4130 ms. 0 hang reports, so no report with the lock held by that thread.
- **Counted:** yes
