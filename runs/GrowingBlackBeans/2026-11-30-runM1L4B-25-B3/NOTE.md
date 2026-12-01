# runM1L4B-25-B3, batch L4B start 25 of 44: group b: PS5_PIN/PS5_PLACE, UP_PREP_UNREAD_HANDLE, RADV_PS5_DISK_CACHE_DRAIN_EXIT, UP_OOT_POLL_BACKOFF removed (2026-11-30)

- Batch L4B, lane 4's second mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 5c3bd38d129e in docs/GrowingBlackBeans/batch-l4b-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, 30 Nov, with the whole cache restored before every start. The read of both mixes is in docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 135k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 215 s, at 2026-11-30 12:22:33 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 1; largest block at the black 1,291 MiB; 16 s under 16 MiB; worst frame after the black 1,453 ms; load 22 s; field walk 17.54 fps; distinct failed shapes 0.
