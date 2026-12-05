# run1884-t196-arms-HF1-load

One start of the T196 kits (handheld, route from the field through the big load to the area past the field): an entry-check control, a control, or a test switch.

- **Kit:** t196-arms
- **Arm:** HF1 (heap reserve fix: EDEN_UP_W_HEAP_RESERVE_FIX=1; the heap's 64 MiB spare is set up as two 32 MiB pieces, each by its own call)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 526 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk, the big load, then a stand in the area past the field
- **Date:** 2026-11-18
- **Result:** The switch was read and the spare filled in two 32 MiB pieces, none cut short. The screen recording did not start in this start, so there are no screen or flash counts for it. Script end after 526 s; fps median 14, last 13.
- **Counted:** yes
