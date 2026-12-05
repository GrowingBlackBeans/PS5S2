# run1461-fps179-A2-twoframes

One start of the early 14 Nov probe kits (handheld, 1x): frame-ahead variants, a shader cold start, guard probes or a graphics scale tier.

- **Kit:** fps-ahead
- **Arm:** A (two frames in flight: EDEN_UP_AHEAD_TWO=1, EDEN_UP_AHEAD_GUARD_SLOTS=2)
- **Build:** T181
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** script_stopped, 267 s
- **script:** route-field-to-past-field.t175-stand.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, with a stand at the gate
- **Date:** 2026-11-14
- **Result:** The script stopped at 267 s: a wait in the field ran out before the load. Whole-run median 55.5 fps is the field, not the area past the field. No measure, not counted.
- **Counted:** no (the script's wait before the load ran out (25 looks), so the start never reached the measure)
