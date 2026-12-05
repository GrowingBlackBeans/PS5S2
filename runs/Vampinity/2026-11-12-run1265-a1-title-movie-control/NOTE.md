# run1265-a1-title-movie-control

One start of the title-movie kit: docked on T132/T134, no button pressed, the title movie played to its end.

- **Kit:** title-av1
- **Arm:** A control (4 decoder threads, frame delay auto), first start of its settings (cold shader store)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 200 s
- **script:** zelda-title-movie-to-end.txt
- **available_vram_gib:** 6.00
- **Route:** the title left alone with no button until the title movie ends
- **Date:** 2026-11-12
- **Result:** The title movie dropped 709 frames over its 99 s. In the heavy stretch after the cut (movie 10.9 to 29.2 s) 494 were dropped (45%), about 33 pictures a second shown. The game still presented 60 fps; logo hitch 96 ms.
- **Counted:** yes
