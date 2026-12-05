# run2025-b2-HSD3-load

Part of the handheld load-switch block of 19 Nov: T191, handheld, v4.0, SD and DP arms against controls.

- **Kit:** b2-load
- **Arm:** SD (control + EDEN_NX2_TC_SUPERSEDED=1 + EDEN_UP_DRAIN_TO_POOL=1) (start SD3)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 507 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard field route: the save loads in the field, the script walks to the gate, the big load starts, then a screenshot look and a stick push in the area past the field, ending about 300 s after the load mark
- **Date:** 2026-11-19
- **Result:** Ended at the script end (507 s). Handheld, T191. Black at the load 17.2 s, 0 s under 2 fps, worst frame 0.96 s, no memory wait logged, 0 block waits, back at 10 fps 20 s after the load mark.
- **Counted:** yes
