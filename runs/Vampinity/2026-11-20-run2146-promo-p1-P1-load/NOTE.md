# run2146-promo-p1-P1-load

One start of the promotion kit (docked, T201, play settings v4.0b, scripted route from the field to the area past the field); the kit read compared each start with this kit's own 5 controls.

- **Kit:** promo
- **Arm:** P (control + park wait: the memory-wait path parks instead of spinning)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 504 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Ended script_end, no crash, no hang, store reused, 0 lost waits, 0 last tries. Field 21.55 new pictures a second (recording), black at the load 34.4 s, 83 s from the load to 12 fps, after the load 14.31, last minute 14.87 fps, worst frame at the load 7548 ms. Hang watch event at load+23 (inside the black). Frame of 1.15 s at load+166. The recording shows another HDMI source between black spans at load+37 to +72: a capture fault, kept out of the counts, so the after count and flash count are less sure.
- **Counted:** yes
