# runM1L5-32-C16, batch L5 start 32 of 32: control (2026-12-07)

- Batch L5, lane 5's memory and runtime mixes, each on its own title-built store, against a store control s (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 4c50473dc6af in docs/GrowingBlackBeans/batch-l5-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting (7 Dec, 378 minutes), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-l5-read-2026-12-07.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 136k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 219 s, at 2026-12-07 13:19:19 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start from this copy).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 2; largest block at the black 1,132 MiB; 20 s under 16 MiB; worst frame after the black 1,253 ms; load 20.2 s; field walk 19.21 fps; distinct failed shapes 1.
