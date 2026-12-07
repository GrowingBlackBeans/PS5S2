# runM1L5-25-M4, batch L5 start 25 of 32: m: the memory mix (STREAM_RING_MIB, TC_SCRATCH_KEEP_MIB, NX2_TRANSCODE_KEEP_MIB, GMMU_SPARSE, PS5_LAZY_PRESENT, VMA_BLOCK_MIB) removed, on its own store l5-m (2026-12-07)

- Batch L5, lane 5's memory and runtime mixes, each on its own title-built store, against a store control s (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 4c50473dc6af in docs/GrowingBlackBeans/batch-l5-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting (7 Dec, 378 minutes), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-l5-read-2026-12-07.md.
- Boot from its own store l5-m: prep_48fc9457 reused, 80,770 known, 0 left, 1 record read (1 own), Total Pipeline Count 1, as its proof start; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 139k).
- Whole-cache restore before this start: copy l5-m (made 2026-12-06 02:29:11), 24 files, 2.0 GiB, 198 s, at 2026-12-07 11:57:39 (the runner's clock); read back 18 + 13 files; user-cache digest e0a4c93faf61, cache digest 55ec20b42c98 (the same in every start from this copy).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 39; largest block at the black 1,029 MiB; 210 s under 16 MiB; worst frame after the black 10,532 ms; load 31.8 s; field walk 19.10 fps; distinct failed shapes 9.
