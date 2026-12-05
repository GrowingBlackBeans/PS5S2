# run2164-promo-p4-K4-load

One start of the promotion kit (docked, T201, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each start with this kit's own 5 controls.

- **Kit:** promo
- **Arm:** K (control + the three keep lines: keep reserve for lost waits)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 512 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused, 0 lost waits, 0 last tries. Field 18.69 new pictures a second (recording), black at the load 28.3 s, 72 s from the load to 12 fps, after the load 13.31, last minute 13.23 fps, worst frame at the load 5872 ms. Keep only, shortest black of the kit (28.3 s). Long wait at the app exit (43 failed 100 MiB allocations), as in run2161.
- **Counted:** yes
