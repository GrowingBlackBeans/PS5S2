# runM1L4B-27-D3, batch L4B start 27 of 44: group d: JIT_DISPATCH_BITS, UP_FIRST_START_LIST_WRITE, UP_DRIVER_CACHE_EVERY, UP_TC_SHORT_COLLECT removed (2026-11-30)

- Batch L4B, lane 4's second mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 5c3bd38d129e in docs/GrowingBlackBeans/batch-l4b-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, 30 Nov, with the whole cache restored before every start. The read of both mixes is in docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 139k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 216 s, at 2026-11-30 12:45:41 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 5; largest block at the black 1,104 MiB; 24 s under 16 MiB; worst frame after the black 1,369 ms; load 21.8 s; field walk 18.76 fps; distinct failed shapes 2.
