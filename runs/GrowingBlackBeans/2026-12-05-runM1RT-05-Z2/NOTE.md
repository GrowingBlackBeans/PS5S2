# runM1RT-05-Z2, batch RT start 5 of 12: z: MEMORY_REPORT_THREAD alone (=1) removed (2026-12-05)

- Batch RT, the memory report thread out alone (a confirm of 9B's after-the-black stall) (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 94587af6c674 in docs/GrowingBlackBeans/batch-rt-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting (5 Dec, sitting 2; sitting 1 loaded the wrong save and is not packed), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-rt-read-2026-12-05.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 136k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 238 s, at 2026-12-05 15:57:41 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 21; largest block at the black 1,128 MiB; 28 s under 16 MiB; worst frame after the black 2,992 ms; load 24.7 s; field walk 18.66 fps; distinct failed shapes 5.
