# runM1L4S-31-G3, batch L4S start 31 of 44: g: MESA_SHADER_CACHE_MAX_SIZE alone removed (2026-11-30)

- Batch L4S, lane 4's singles (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules ba9379ddc3a7 in docs/GrowingBlackBeans/batch-l4s-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, the night of 2026-11-30, with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-l4s-read-2026-12-01.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 136k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 696 s, at 2026-12-01 08:51:40 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 3; largest block at the black 1,303 MiB; 34 s under 16 MiB; worst frame after the black 1,236 ms; load 22.4 s; field walk 19.54 fps; distinct failed shapes 1.
