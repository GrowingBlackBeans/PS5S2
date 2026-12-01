# runM1L4-03-Q1, batch L4 start 3 of 40: group q: PIPELINE_MEMORY_GATE_MIB/_MS/_WORKERS, MESA_SHADER_CACHE_MAX_SIZE, UP_STALE_TARGETS, UP_OOT_POLL_BACKOFF removed (2026-11-29)

- Batch L4, lane 4's first mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 933454efc152 in docs/GrowingBlackBeans/batch-l4-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, night of 29-30 Nov, with the whole cache restored before every start. The read of both mixes is in docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 138k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 219 s, at 2026-11-29 20:35:46 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 240; largest block at the black 1,136 MiB; 286 s under 16 MiB; worst frame after the black 37,954 ms; load none (not measured) s; field walk 19.17 fps; distinct failed shapes 11.
