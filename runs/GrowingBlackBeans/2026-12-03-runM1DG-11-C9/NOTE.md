# runM1DG-11-C9, batch DG start 11 of 19: control (2026-12-03)

- Batch DG, D's guest-write-wait G on the clean seed (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules e77a8ba06aab in docs/GrowingBlackBeans/batch-dg-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), three sittings (starts 1-2 on 3 Dec; 4-16 and 3 the night of 3-4 Dec; 17-19 on 4 Dec, amendment 3), with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-dg-read-2026-12-04.md.
- Boot from the clean seed (cs1): 80,770 known, 0 records read, Total Pipeline Count 0, no driver pipeline cache loaded; settings as written. Crashed 398 s into the start, during the clean seed's load (after the gate at line 92): SIGSEGV (invalid memory access), code 2, address 0x0000001004000020 on VkPipelineBuilder at 0x00000008000b8766 (outside the app's code: a system library or generated code). The same address and code location in all three crashed controls. By amendment 3 it stays in the batch and isn't an eligible control.
- Field state normal (state-check: median ring words a frame 90-140 s 169k).
- Whole-cache restore before this start: copy cs1 (made 2026-12-03 11:06:19), 10 files, 1.6 GiB, 160 s, at 2026-12-03 21:31:55 (the runner's clock); read back 13 + 0 files; user-cache digest 91a0338de0b7, cache digest a981b53074ca (the same in every start).
- VMA dumps left on the console: 0.
- No numbers: the start crashed before the script ended.
