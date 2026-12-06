# run2348-n3-p3-P3-load

Indoor talk-route starts (23-25 Nov): the field, the big load into the town, a door, inside a building, the walk up to a person and the talk. Kits n3, n2r, np, t217 and sr.

- **Kit:** n3
- **Arm:** P3 (EDEN_UP_L1639_PARK_WAIT=1)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78757)
- **ending:** script_stopped, 474 s
- **script:** route-n3-talk.txt
- **available_vram_gib:** 6.00
- **Route:** indoor talk route (N3): field, big load, town, a door, inside, the walk up and the talk presses
- **Date:** 2026-11-23
- **Result:** stall then went on: a 9.6 s frame in the town at load +180 s (three threads waited 5.2 s at once), then 8 to 9.5 fps for the rest of the walk; the door look timed out (line 153) and the script stopped. Field 22.09 fps.
- **Counted:** yes
