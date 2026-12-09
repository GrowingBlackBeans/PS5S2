# runM1L7-20-Y3, batch L7 start 20 of 28: code-memory reserve 256 out (EDEN_NX2_CRAM_RESERVE_MIB removed) (2026-11-27)

- Batch L7, lane 7's re-opened lines (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules f79d40a9ebd4 with amendments 1 and 2 in docs/GrowingBlackBeans/batch-l7-rules/). Run on the runner (Vampinity's PR 38 at 31ace18) with the whole cache restored before every start; 28 of 28 counted, 12 eligible controls, none in the fast state. The read is in docs/GrowingBlackBeans/batch-l7-read-2026-11-27.md.
- Sitting: the redo's 14 fast-state starts, run again (night of 27 Nov).
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written; script done; the log is cut at the close, 13.3 s after script_done (the scorer reads end_kind log_cut), and every window closes before the cut, so the numbers are complete; an arm start counts on finishing the script. (Corrected 9 Dec 2026: this line said the app closed cleanly.)
- Field state normal (state-check: median ring words a frame 90-140 s 135k, at 110k or more).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 204 s, at 2026-11-27 12:54:34 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 1; largest block at the black 1,067 MiB; 6 s under 16 MiB; worst frame after the black 1,201 ms; load 16.7 s; field walk 18.82 fps; distinct failed shapes 0.
