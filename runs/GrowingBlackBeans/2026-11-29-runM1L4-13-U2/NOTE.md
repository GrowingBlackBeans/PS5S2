# runM1L4-13-U2, batch L4 start 13 of 40: group u: UP_IR_FREE_RUNTIME, JIT_CACHE_MIB, NX2_RADV_MESH_COMPUTE_LATE_DEREFS, RADV_PS5_DISK_CACHE_DRAIN_EXIT removed (2026-11-29)

- Batch L4, lane 4's first mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 933454efc152 in docs/GrowingBlackBeans/batch-l4-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, night of 29-30 Nov, with the whole cache restored before every start. The read of both mixes is in docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 136k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 206 s, at 2026-11-29 22:30:53 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 0; largest block at the black 1,150 MiB; 12 s under 16 MiB; worst frame after the black 1,263 ms; load 11.4 s; field walk 18.70 fps; distinct failed shapes 0.
