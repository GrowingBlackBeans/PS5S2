# run1267-d1-title-movie-av1-threads8-delay4

One start of the title-movie kit: docked on T132/T134, no button pressed, the title movie played to its end.

- **Kit:** title-av1
- **Arm:** D (control + EDEN_NX2_AV1_THREADS=8 + EDEN_NX2_AV1_FRAME_DELAY=4), cold shader store
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 194 s
- **script:** zelda-title-movie-to-end.txt
- **available_vram_gib:** 6.00
- **Route:** the title left alone with no button until the title movie ends
- **Date:** 2026-11-12
- **Result:** 87 frames dropped over the movie: 47 (7.3%) in the first 10.8 s, then 15 (2.4%) from 10.8 to 21.0 s. No freeze longer than 7 frames on the video.
- **Counted:** yes
