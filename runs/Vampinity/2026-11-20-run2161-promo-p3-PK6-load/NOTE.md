# run2161-promo-p3-PK6-load

One start of the promotion kit (docked, T201, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each start with this kit's own 5 controls.

- **Kit:** promo
- **Arm:** PK (control + park wait + the three keep lines)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 503 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused, 0 lost waits, 0 last tries. Field 21.74 new pictures a second (recording), black at the load 35.9 s, 78 s from the load to 12 fps, after the load 13.91, last minute 14.53 fps, worst frame at the load 11216 ms. A held picture of 5.7 s at load+171 (the only one over 5 s besides run2165). Long wait at the app exit (44 failed 100 MiB allocations), as in run2164. Hang watch event at load+27 (inside the black).
- **Counted:** yes
