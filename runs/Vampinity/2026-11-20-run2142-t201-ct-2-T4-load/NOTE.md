# run2142-t201-ct-2-T4-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** T (control + the buffer back-trims port: less work per draw on the binding thread)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 532 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.8 fps, black at the load 30.8 s, 64 s from the load to 12 fps, after the load 13.19 fps and a 5 s median fence of 57.8 ms, worst frame at the short walk 1022 ms. The buffer trims acted. After fence 57.8 ms is below the controls, but the weighted fence (60.2) and after fps are not. The only T start with a frame of 560 ms or more at the short walk (1.0 s).
- **Counted:** yes
