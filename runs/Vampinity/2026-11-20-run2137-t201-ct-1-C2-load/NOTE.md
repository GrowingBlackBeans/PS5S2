# run2137-t201-ct-1-C2-load

One start of the T201 ports kit (docked, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each port start with the controls of its own part.

- **Kit:** t201
- **Arm:** C (control + the claim-first port: each batch of the GPU's own cached writes leaves the GPU-written ranges before any is applied)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 513 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused. Field 18.8 fps, black at the load 25.6 s, 61 s from the load to 12 fps, after the load 13.23 fps and a 5 s median fence of 58.9 ms, worst frame at the short walk 320 ms. 0 ranges on GPU-written data. After fps ties the nearest control, fence inside the controls: a mixed start. Hang watch event at load+25.
- **Counted:** yes
