# run1644-gate190-CB2-unset

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-gate
- **Arm:** CB (control: the owner's play settings plus two test lines, fix switch unset)
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 509 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Second gate sitting. Ran to script end (509 s). Black at the load 28.0 s, 9.4 s under 1 fps, 13.5 fps in the stay, longest named wait 1.53 s. The gate passed on this and the previous start: store reused, build recognised, fix off, 26 named wait lines in 13 pairs, 0 hang reports.
- **Counted:** yes
