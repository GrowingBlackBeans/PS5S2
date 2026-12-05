# runM1I1-04-S1, batch I1 start 4 of 18: s: EDEN_UP_GPU_PASS_TIME=1 added (frame shape, game speed, load census, per-pass GPU time) (2026-12-04)

- Batch I1, three log-only instruments (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules b850d5cfb460 in docs/GrowingBlackBeans/batch-i1-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting (4 Dec, the rerun under amendment 2; the first sitting's gate misses are not packed), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-i1-read-2026-12-04.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 138k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 206 s, at 2026-12-04 08:31:45 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 17; largest block at the black 1,220 MiB; 40 s under 16 MiB; worst frame after the black 2,666 ms; load 22.4 s; field walk 18.56 fps; distinct failed shapes 3.
