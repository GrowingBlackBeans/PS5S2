# runM1L7W-20-A3, batch L7W start 20 of 36: a: JIT_TABLE alone (the direct page table; page reuse stops acting with it) removed (2026-12-01)

- Batch L7W, the JIT set's six lines alone (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 01f5e7c8dbf5 in docs/GrowingBlackBeans/batch-l7w-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, the night of 2026-12-01, with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-l7w-read-2026-12-02.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 138k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 700 s, at 2026-12-01 20:51:42 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 22; largest block at the black 1,185 MiB; 28 s under 16 MiB; worst frame after the black 2,638 ms; load 26.4 s; field walk 18.31 fps; distinct failed shapes 4.
