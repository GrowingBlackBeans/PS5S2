# run1270-d2-title-movie-av1-threads8-delay4

One start of the title-movie kit: docked on T132/T134, no button pressed, the title movie played to its end.

- **Kit:** title-av1
- **Arm:** D (control + EDEN_NX2_AV1_THREADS=8 + EDEN_NX2_AV1_FRAME_DELAY=4), warm shader store
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 175 s
- **script:** zelda-title-movie-to-end.txt
- **available_vram_gib:** 6.00
- **Route:** the title left alone with no button until the title movie ends
- **Date:** 2026-11-12
- **Result:** 74 frames dropped, the fewest of the six: 27 (4.3%) in the first 10.4 s of the movie, then 12 (2.0%) from 10.4 to 20.6 s. A few single 42 to 49 ms frames in play, 60 fps held.
- **Counted:** yes
