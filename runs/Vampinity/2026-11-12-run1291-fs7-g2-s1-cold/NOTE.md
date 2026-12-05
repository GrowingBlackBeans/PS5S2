# run1291-fs7-g2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v7
- **Arm:** g2 cold (g1 + EDEN_STREAM_RING_MIB=64 + EDEN_VMA_BLOCK_MIB=8, keep-arenas line removed; empty caches)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 629 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** The first true first start to reach the script's end. A near miss: two door surges (+608 and +576 MiB, handed back), pool at 0 MiB for about 6 s, 64 driver refusals, 22 images refused, the longest first-scene black yet (85 s), and a 12 s near-freeze on arrival. The pool never recovered above 46 MiB outside. The card marks it not valid for fps and flashes.
- **Counted:** yes
