# run2122-t201-entry-DC1-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** DC (control: v4.0b plus the two test lines, no port switch)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 527 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.4 fps, black at the load 32.5 s, 79 s from the load to 12 fps, after the load 12.81 fps and a 5 s median fence of 59.5 ms, worst frame at the short walk 303 ms. One Hang watch event at load+27, inside the black of the load.
- **Counted:** yes
