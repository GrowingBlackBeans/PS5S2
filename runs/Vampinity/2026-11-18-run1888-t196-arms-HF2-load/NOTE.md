# run1888-t196-arms-HF2-load

One start of the T196 kits (handheld, route from the field through the big load to the area past the field): an entry-check control, a control, or a test switch.

- **Kit:** t196-arms
- **Arm:** HF2 (heap reserve fix: EDEN_UP_W_HEAP_RESERVE_FIX=1; the heap's 64 MiB spare is set up as two 32 MiB pieces, each by its own call)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 523 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk, the big load, then a stand in the area past the field
- **Date:** 2026-11-18
- **Result:** The switch acted as in HF1. Script end after 523 s; fps median 14, last 14. One of the two HF starts had the slowest big load of the batch; with two starts that can be luck.
- **Counted:** yes
