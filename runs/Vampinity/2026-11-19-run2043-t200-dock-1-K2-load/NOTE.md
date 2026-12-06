# run2043-t200-dock-1-K2-load

Part of the keep-block kit of 19 Nov: the T200 build (docked, v4.0) with controls, keep, spare and heap-fix arms, then T199's entry and idle-submit starts.

- **Kit:** t200
- **Arm:** K (control + crash-file switches + keep block: EDEN_UP_SIGNAL_STACK=1, EDEN_UP_LOST_STOP=1, EDEN_UP_LOST_KEEP=6)
- **Build:** T200
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 521 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-19
- **Result:** One game thread lost its wait at 249 s and its last try at 259 s; keep rescued it (keep 5/6 left), no crash, ran to the script end (521 s). Back to 12 fps 305 s after the load. At the exit the saving of the driver's shader cache found no memory (the old file was kept). Three Hang watch events.
- **Counted:** yes
