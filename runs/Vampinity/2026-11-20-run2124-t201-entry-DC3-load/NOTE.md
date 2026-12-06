# run2124-t201-entry-DC3-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** DC (control: v4.0b plus the two test lines, no port switch)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 519 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.6 fps, black at the load 42.9 s, 113 s from the load to 12 fps, after the load 11.65 fps and a 5 s median fence of 59.3 ms, worst frame at the short walk 6894 ms. The worst control of the day: a 6.9 s frame at the short walk and 113 s to recover.
- **Counted:** yes
