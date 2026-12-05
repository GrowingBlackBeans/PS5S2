# run2125-t201-h-1-H1-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** H (control + the heap tidy-up port: the game's texture heap tidy-up may start at most once a second)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 522 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.6 fps, black at the load 27.7 s, 82 s from the load to 12 fps, after the load 13.28 fps and a 5 s median fence of 58.7 ms, worst frame at the short walk 861 ms. The tidy-up applied (apply line once for the load, no skip line). It has no control in its own part. A frame of 560 ms or more at the short walk.
- **Counted:** yes
