# runM1DG-12-G3, batch DG start 12 of 19: g: EDEN_UP_GUEST_WRITE_WAIT_MS=10000 (a guest write waits the 2 s default instead: D's G) removed (2026-12-03)

- Batch DG, D's guest-write-wait G on the clean seed (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules e77a8ba06aab in docs/GrowingBlackBeans/batch-dg-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), three sittings (starts 1-2 on 3 Dec; 4-16 and 3 the night of 3-4 Dec; 17-19 on 4 Dec, amendment 3), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-dg-read-2026-12-04.md.
- Boot from the clean seed (cs1): 80,770 known, 0 records read, Total Pipeline Count 0, no driver pipeline cache loaded; settings as written. Script done; the app closed cleanly.
- Field state normal (state-check: median ring words a frame 90-140 s 222k).
- Whole-cache restore before this start: copy cs1 (made 2026-12-03 11:06:19), 10 files, 1.6 GiB, 160 s, at 2026-12-03 21:41:35 (the runner's clock); read back 13 + 0 files; user-cache digest 91a0338de0b7, cache digest a981b53074ca (the same in every start).
- VMA dumps left on the console: 0.
- Graphics refusals to script_end 11; largest block at the black 923 MiB; 34 s under 16 MiB; worst frame after the black 32,359 ms; load 165.6 s; field walk 13.72 fps; distinct failed shapes 4.
