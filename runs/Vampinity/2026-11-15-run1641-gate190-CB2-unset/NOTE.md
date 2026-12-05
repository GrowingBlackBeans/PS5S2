# run1641-gate190-CB2-unset

One start of the T190 tests (handheld, 1x, load route, same save and shader store).

- **Kit:** t190-gate
- **Arm:** CB (control: the owner's play settings plus two test lines, fix switch unset)
- **Build:** T190
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 257 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** First gate sitting. Crashed after 257 s at the field load on a game thread (CPUCore_3), nothing taken away: largest free block 0 of 12,352 MiB, 114 images and 10 buffers refused. The log shows the stuck-lock form: the thread that copies finished downloads back waited 12.7 s for a block while holding the lock the drawing side needs, and a hang report came 4 s before the crash. The gate failed on this start.
- **Counted:** yes
