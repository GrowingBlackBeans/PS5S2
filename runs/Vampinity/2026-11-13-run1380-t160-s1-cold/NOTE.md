# run1380-t160-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t160-start
- **Arm:** s1 first start on T160 (play settings v3.3, handheld, 1x; Continue from a house save)
- **Build:** T160
- **store_at_boot:** no store line in the log
- **ending:** script_end, 252 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** Continue from a house save, out of the door, the arrival and a short walk (long title wait for a cold store)
- **Date:** 2026-11-13
- **Result:** Script end at 252 s. The boot rebuilt the kept shader store before the title (game start at 66 s). No crash; about 31 fps median across the two starts.
- **Counted:** yes
