# run2051-t200-dock-3-K4-load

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
- **Result:** Keep start. Four threads lost their waits at 404 s and two more at 424 s; three last tries lost (414, 414, 434 s) and keep rescued all three, no crash. Same speed as the other starts until the big load, then it never climbed out of the stall: about 8 fps at the script end (521 s). The stall began 194 s before its first lost wait, so the rescue did not cause it. Two Hang watch events.
- **Counted:** yes
