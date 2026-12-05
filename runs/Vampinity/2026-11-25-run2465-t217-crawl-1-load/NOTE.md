# run2465-t217-crawl-1-load

Indoor talk-route starts (23-25 Nov): the field, the big load into the town, a door, inside a building, the walk up to a person and the talk. Kits n3, n2r, np, t217 and sr.

- **Kit:** t217
- **Arm:** crawl-1 (+ EDEN_UP_SKIPDRAW_COUNT=1, EDEN_UP_EMPTY_DRAW_STATS=1, EDEN_UP_ENCORE_STALL_SNAPSHOT=1)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ending:** crash, 236 s
- **script:** route-t217-crawl.txt
- **available_vram_gib:** 6.00
- **Route:** crawl route (the indoor talk route with the door re-look)
- **Date:** 2026-11-25
- **Result:** crash in the big load: Hang watch, then SIGSEGV in generated code with 0 MiB in the largest free block. The skip count worked: 786 rejected draws, 2,722 pipeline draws.
- **Counted:** yes
