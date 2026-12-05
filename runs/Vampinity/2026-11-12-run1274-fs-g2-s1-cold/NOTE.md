# run1274-fs-g2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v6
- **Arm:** G2 cold (G1 + eight fix switches: EDEN_UP_HLE_REPLY_BUFFER=1, EDEN_UP_HLE_OOM_RETRY=1, EDEN_UP_DECODE_KEPT_LEVELS=2, EDEN_UP_GUEST_WRITE_WAIT_MS=10000, EDEN_UP_HEAP_STEAL=3, EDEN_UP_JIT_LEND_UNDER_FLOOR=2, EDEN_UP_DRAW_ENUM_GUARD=2, EDEN_UP_FRAME_WAIT_PROGRESS=30; empty caches)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 524 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** First start with the fixes on. Past the black screen, in the house the picture froze about 10 s (most likely the 10 s game-memory wait running out) and the graphics back thread crashed reading game memory at 524 s. The door prompt never came.
- **Counted:** yes
