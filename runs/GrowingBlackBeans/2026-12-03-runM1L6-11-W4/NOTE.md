# runM1L6-11-W4, batch L6 start 11 of 12: w: the kernel resource cap alone (KERNEL_RESOURCE_MIB=8) removed (2026-12-03)

- Batch L6, lane 6c's kernel resource cap out alone (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 82e1f633cf5d in docs/GrowingBlackBeans/batch-l6-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting (2026-12-03), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-l6-read-2026-12-03.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 136k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 213 s, at 2026-12-03 09:11:09 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 13; largest block at the black 1,074 MiB; 40 s under 16 MiB; worst frame after the black 2,054 ms; load 22.9 s; field walk 18.99 fps; distinct failed shapes 3.
