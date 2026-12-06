# run1301-fs8-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v8-v9
- **Arm:** r1 (v7 g2 settings: two builders, memory gate, ring 64, VMA 8), cold
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 545 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start. First-scene black 69 s; std::bad_alloc in the file-service thread (902,912 bytes, largest free block 3 MiB) about 2 s after the door press, at 545 s.
- **Counted:** yes
