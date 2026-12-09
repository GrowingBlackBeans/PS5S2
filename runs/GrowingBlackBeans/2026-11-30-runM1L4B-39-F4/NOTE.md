# runM1L4B-39-F4, batch L4B start 39 of 44: group f: UP_KEEP_BOOT_PIPELINES/_FLOOR_MIB, RADV_PS5_DISK_CACHE_SKIP_KNOWN, UP_OOT_FAST_LOOKUP, JIT_CACHE_MIB removed (2026-11-30)

- Batch L4B, lane 4's second mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 5c3bd38d129e in docs/GrowingBlackBeans/batch-l4b-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, 30 Nov, with the whole cache restored before every start. The read of both mixes is in docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the log is cut at the close, 10.8 s after script_done (the scorer reads end_kind log_cut), and every window closes before the cut, so the numbers are complete; an arm start counts on finishing the script. (Corrected 9 Dec 2026: this line said the app closed cleanly.)
- Field state normal (state-check: median ring words a frame 90-140 s 138k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 207 s, at 2026-11-30 14:57:52 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 12; largest block at the black 1,138 MiB; 28 s under 16 MiB; worst frame after the black 3,616 ms; load 20 s; field walk 19.28 fps; distinct failed shapes 3.
