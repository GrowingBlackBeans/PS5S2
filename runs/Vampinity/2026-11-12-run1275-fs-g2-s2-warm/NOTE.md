# run1275-fs-g2-s2-warm

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** t134-v6
- **Arm:** G2 warm (fixes on, caches from start 1)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** crash, 457 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Second start with the fixes on. The reply-buffer fix acted (about 218,000 allocations saved), but the file-service thread still ran out of memory inside the file read itself (613,465 bytes), about 1 s after the door press, at 457 s.
- **Counted:** yes
