# run1865-m191ts-SD1-load

One start of the 18 Nov reverse-order batches on the load route (handheld): a control or an arm of TC_SUPERSEDED, DRAIN_TO_POOL, keep-pass or park wait.

- **Kit:** m191ts-reverse
- **Arm:** SD1 (EDEN_NX2_TC_SUPERSEDED=1 + EDEN_UP_DRAIN_TO_POOL=1)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 518 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the field, one big load into the area past the field, then a stand and short walk there
- **Date:** 2026-11-18
- **Result:** Black at the load 19.2 s, no time under 2 fps, no memory waits, worst frame in the 0.8 to 1.4 s range of the stack. A guest abort while closing.
- **Counted:** yes
