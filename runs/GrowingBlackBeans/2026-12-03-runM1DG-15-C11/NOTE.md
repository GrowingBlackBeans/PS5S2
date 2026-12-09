# runM1DG-15-C11, batch DG start 15 of 19: control (2026-12-03)

- Batch DG, D's guest-write-wait G on the clean seed (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules e77a8ba06aab in docs/GrowingBlackBeans/batch-dg-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), three sittings (starts 1-2 on 3 Dec; 4-16 and 3 the night of 3-4 Dec; 17-19 on 4 Dec, amendment 3), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-dg-read-2026-12-04.md.
- Boot from the clean seed (cs1): 80,770 known, 0 records read, Total Pipeline Count 0, no driver pipeline cache loaded; settings as written. Script done; the log is cut at the close, 14.2 s after script_done (the scorer reads end_kind log_cut), and every window closes before the cut, so the numbers are complete; a control cut at the close counts in this batch (DG's rules), and the read counted it. (Corrected 9 Dec 2026: this line said the app closed cleanly.)
- Field state normal (state-check: median ring words a frame 90-140 s 256k).
- Whole-cache restore before this start: copy cs1 (made 2026-12-03 11:06:19), 10 files, 1.6 GiB, 162 s, at 2026-12-03 22:18:04 (the runner's clock); read back 13 + 0 files; user-cache digest 91a0338de0b7, cache digest a981b53074ca (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 2; largest block at the black 996 MiB; 30 s under 16 MiB; worst frame after the black 30,460 ms; load 158.6 s; field walk 12.24 fps; distinct failed shapes 1.
