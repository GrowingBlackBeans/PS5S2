# run1266-b1-title-movie-av1-threads8

One start of the title-movie kit: docked on T132/T134, no button pressed, the title movie played to its end.

- **Kit:** title-av1
- **Arm:** B (control + EDEN_NX2_AV1_THREADS=8), cold shader store
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 195 s
- **script:** zelda-title-movie-to-end.txt
- **available_vram_gib:** 6.00
- **Route:** the title left alone with no button until the title movie ends
- **Date:** 2026-11-12
- **Result:** 172 frames dropped over the movie. Worst stretch was the first 10.9 s of the movie (56, 8.5%, the title still loading), then 37 (5.8%) from 10.9 to 21.5 s.
- **Counted:** yes
