# run2139-t201-ct-2-C3-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** C (control + the claim-first port: each batch of the GPU's own cached writes leaves the GPU-written ranges before any is applied)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 516 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.3 fps, black at the load 30.9 s, 78 s from the load to 12 fps, after the load 12.81 fps and a 5 s median fence of 60.1 ms, worst frame at the short walk 564 ms. 0 ranges on GPU-written data. After fps 12.81 and fence 60.1 ms, both worse than both ct-2 controls.
- **Counted:** yes
