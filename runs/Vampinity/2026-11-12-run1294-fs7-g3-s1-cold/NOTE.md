# run1294-fs7-g3-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v7
- **Arm:** g3 cold (v6 G1 + EDEN_STREAM_RING_MIB=64 + EDEN_VMA_BLOCK_MIB=8, keep-arenas line removed, eight builders; empty caches)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 517 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** First start with the hand-backs only. Black screen 48 s; std::bad_alloc in the file-service thread (the same 902,912 byte request) about 2 s after the door press, at 517 s.
- **Counted:** yes
