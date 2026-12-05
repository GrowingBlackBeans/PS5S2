# runM1I1-14-C5, batch I1 start 14 of 18: control (2026-12-04)

- Batch I1, three log-only instruments (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules b850d5cfb460 in docs/GrowingBlackBeans/batch-i1-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting (4 Dec, the rerun under amendment 2; the first sitting's gate misses are not packed), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-i1-read-2026-12-04.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 135k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 210 s, at 2026-12-04 10:27:22 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 14; largest block at the black 1,205 MiB; 38 s under 16 MiB; worst frame after the black 3,010 ms; load 24.8 s; field walk 19.63 fps; distinct failed shapes 3.
