# run1663-ovb188-HH1-hogtrace

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-trace
- **Arm:** HH (CB + EDEN_UP_HITCH_TRACE=1 + EDEN_TEST_POOL_HOG_MIB=512)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 517 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the walk in the field, the big load, then a stay in the area past the field (the standard route)
- **Date:** 2026-11-15
- **Result:** Hitch log on, 512 MiB taken away. Crashed after 517 s, about 15 s after the route had ended, on a game thread: a memory wait ran the full 10 s, the one last try failed and the game crashed at that spot (the whole chain is in the log). Black at the load 79.7 s, 258 s under 1 fps, 3 hang reports.
- **Counted:** yes
