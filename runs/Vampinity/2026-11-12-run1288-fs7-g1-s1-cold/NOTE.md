# run1288-fs7-g1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v7
- **Arm:** g1 cold (G1 + EDEN_NX2_PIPELINE_WORKERS=2 + EDEN_PIPELINE_MEMORY_GATE_MIB=256 + EDEN_PIPELINE_MEMORY_GATE_WORKERS=1: two builders and a memory gate; empty caches)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 542 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** First start with two builders. Black screen at the first scene 61 s; a heap wave of +416 MiB right after the door press; std::bad_alloc in the file-service thread (902,912 byte request) at 542 s, about 10 s after the press.
- **Counted:** yes
