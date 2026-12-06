# run2319-nr1-13-a1c-A1c-load

Never-run screening round 1A (22 Nov): 8 switches that had never run, in 3 arms, on the play build T191 with play settings v4.0b, docked, on the standard route. Starts 3 to 14 of the kit's 14; starts 1 and 2 (21 Nov) are not in this folder set.

- **Kit:** nr1
- **Arm:** A1c (control + EDEN_GPU_FENCE=balanced, EDEN_NX2_MME_NATIVE=1, EDEN_GUEST_SWAP_ALL_POOLS=1, EDEN_UP_L1016_TIMING_SLEEP=1, EDEN_UP_L1016_STATS=1)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** script_end, 530 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-22
- **Result:** ran to the script end, clean. Field 16.44 fps, after the load 11.93 (-2.25 / -1.37 against K5): below every control.
- **Counted:** yes
