# run2052-t200-dock-3-FC4-load

Part of the keep-block kit of 19 Nov: the T200 build (docked, v4.0) with controls, keep, spare and heap-fix arms, then T199's entry and idle-submit starts.

- **Kit:** t200
- **Arm:** FC (control + heap fix only: EDEN_UP_W_HEAP_RESERVE_FIX=1; the control for KS)
- **Build:** T200
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 319 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-19
- **Result:** Heap-fix control, no keep. One game thread lost its wait at 305.7 s and its last try at 315.8 s; the game crashed at 319 s on that thread (about 3 s later). No broken picture before the crash.
- **Counted:** yes
