# run2177-t203-store-SB1-load

Part of the reach-counter kit of 20 Nov: T202 on the standard route with a warm pipeline store, docked controls first, then counter starts docked and handheld (run2177 is the T203 store build start).

- **Kit:** t203
- **Arm:** SB1 (T203 store build start: docked control + EDEN_UP_COMPUTE_WAIT_LOG=1; meant to build a whole-game pipeline store)
- **Build:** T203
- **store_at_boot:** prep_c7869791 new (0)
- **ending:** script_end, 521 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended at the script end (521 s). The 2 h preparation the kit expected did not happen: the boot built this console's own 4,204 recorded pipelines, kept 3,779, with 0 left to prepare, so the whole-game pass (which needs two switches this start did not set) never ran. Back to 12 fps in 73 s, field 18.7 fps. The store is a small boot-list store; the zero counts the gate printed are not verdicts.
- **Counted:** yes
