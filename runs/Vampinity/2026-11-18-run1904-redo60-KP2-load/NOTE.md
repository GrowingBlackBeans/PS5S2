# run1904-redo60-KP2-load

One start of redo60 (T196, handheld, route from the field through the big load to the area past the field): a control, keep-pass, park wait, or both.

- **Kit:** redo60
- **Arm:** KP2 (keep-pass alone: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 236 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk, the big load, then a stand in the area past the field
- **Date:** 2026-11-18
- **Result:** Crashed after 236 s, about 26 s into the big load: an invalid memory access on the GPU fencing thread, at an address outside the app's own code, with the memory pool at 0 MiB free. Whole-run fps median 25, last 18 before it ended. Counted as a result: keep-pass alone crashed once handheld in three starts.
- **Counted:** yes
