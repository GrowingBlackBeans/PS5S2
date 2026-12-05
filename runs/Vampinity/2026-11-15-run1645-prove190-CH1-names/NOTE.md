# run1645-prove190-CH1-names

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-names
- **Arm:** CH (CB + EDEN_UP_HITCH_TRACE=1 + EDEN_TEST_POOL_HOG_MIB=512), fix off
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 512 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** 512 MiB taken away, to see which threads wait. Ran to script end (512 s) but at the floor (257.9 s under 1 fps, black at the load 119.6 s). The copy-back thread (GPUFencingThread) had 15 long waits, all ending with a block; longest landing of a download 7003 ms. 3 hang reports, 1 of them with the buffer cache lock held by that thread.
- **Counted:** yes
