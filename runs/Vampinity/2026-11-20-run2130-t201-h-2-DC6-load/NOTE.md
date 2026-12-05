# run2130-t201-h-2-DC6-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** DC (control: v4.0b plus the two test lines, no port switch)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 513 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.9 fps, black at the load 33.9 s, 78 s from the load to 12 fps, after the load 12.28 fps and a 5 s median fence of 58.8 ms, worst frame at the short walk 261 ms. The weak control of the part (after fps 12.28, weighted fence 64.9 ms); the small H edge rests mostly on it.
- **Counted:** yes
