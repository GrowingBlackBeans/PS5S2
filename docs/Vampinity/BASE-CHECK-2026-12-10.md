# Base check of Vampinity's runs since 3 Dec (10 Dec 2026)

MEASURING.md §1a (PR #105): a post-alpha roadmap result counts only if every start ran on the alpha T186 eboot
(`01.219.028 (Nov 14 2026 23:24:15)`) with the control env changed only by the test's own lines.

**Every Vampinity run folder dated 3 Dec or later is OFF the control's base.** None ran on the alpha's eboot, and each
carries play lines beyond its test's own. The phase 4 lanes (8d park wait pw8d-g and pw9, 6a, 6b, TEX_SHARE l6dtex)
ran on the Dec 3 T191bsq builds (mostly T191bsqW, `Dec 3 2026 20:18:17`) with a play env: from 5 Dec on v4.0d, the
control env plus seven play lines (EDEN_NX2_TC_SUPERSEDED, EDEN_UP_AS_UNMAP_ROUNDUP, EDEN_UP_DRAIN_TO_POOL,
EDEN_UP_GPU_PASS_TIME, EDEN_UP_L1868_PADDED_SQUARE, EDEN_UP_PS5_FAST_CLOCK, EDEN_UP_W_HEAP_RESERVE_FIX); the 6a runs
of 3-4 Dec on v4.0c, four of them. The table gives each kit's own build and count.

These results are labelled "on <build + env>". They can inform, but they don't close a roadmap item, settle a switch or
count toward a phase. Park wait is redone on the agreed base. The rest only if a decision needs it.

How it was checked: the same rule as `tools/stk/base_check.py`, re-implemented in a short script on our side (the build
from each boot trace's compile time, the env from env.txt, the test's lines from declared.json's `arm_lines`), against
GrowingBlackBeans' control env (`runs/GrowingBlackBeans/2026-12-07-runM1L5-01-C1/env.txt`) with swap-ahead 12288.
"Extra lines" counts env lines that differ from the control and aren't the test's own.

| kit | starts | runs | build (compile time) | extra lines |
|---|---|---|---|---|
| t221pc | 1 | 2530 | Nov 28 2026 15:30:56 | 16 |
| t191sr | 1 | 2531 | Nov 30 2026 19:42:04 | 2 |
| t221psqp1 | 2 | 2532-2533 | Nov 28 2026 15:30:56 | 16 |
| t221psqc1 | 1 | 2534 | Nov 28 2026 15:30:56 | 16 |
| t221psqp2 | 1 | 2535 | Nov 28 2026 15:30:56 | 16 |
| t221psqc2 | 1 | 2536 | Nov 28 2026 15:30:56 | 16 |
| t221psqp3 | 1 | 2537 | Nov 28 2026 15:30:56 | 16 |
| t221psqc3 | 1 | 2538 | Nov 28 2026 15:30:56 | 16 |
| t191bsqb | 2 | 2539-2540 | Dec 3 2026 10:21:33 | 2 |
| t221pfvp1 | 1 | 2541 | Nov 28 2026 15:30:56 | 16 |
| t221pfvc1 | 1 | 2542 | Nov 28 2026 15:30:56 | 16 |
| t221pfvp2 | 1 | 2543 | Nov 28 2026 15:30:56 | 16 |
| t221pfvc2 | 1 | 2544 | Nov 28 2026 15:30:56 | 16 |
| t221pfvp3 | 1 | 2545 | Nov 28 2026 15:30:56 | 16 |
| t221pfvc3 | 1 | 2546 | Nov 28 2026 15:30:56 | 16 |
| t191bsqwb | 2 | 2547-2548 | Dec 3 2026 20:18:17 | 2 |
| t191bsqfl | 2 | 2549-2550 | Dec 3 2026 10:21:33 | 2 |
| t191bsqfl | 1 | 2551 | Dec 3 2026 10:21:33 | 4 |
| t221pflt1 | 1 | 2552 | Nov 28 2026 15:30:56 | 16 |
| t221pflt2 | 1 | 2553 | Nov 28 2026 15:30:56 | 16 |
| t221pflt3 | 1 | 2554 | Nov 28 2026 15:30:56 | 16 |
| t191bsqwb | 1 | 2555 | Dec 3 2026 20:18:17 | 4 |
| wctl | 1 | 2556 | Dec 3 2026 20:18:17 | 4 |
| l6amaxres | 6 | 2557-2562 | Dec 3 2026 20:18:17 | 4 |
| l6bmov | 2 | 2563-2564 | Dec 3 2026 20:18:17 | 4 |
| l6av40d | 3 | 2565-2567 | Dec 3 2026 20:18:17 | 4 |
| l6ccross | 8 | 2568-2581 | Dec 3 2026 10:21:33 | 4 |
| l6ccross | 8 | 2570-2583 | Dec 3 2026 20:18:17 | 4 |
| l6dtex | 6 | 2584-2589 | Dec 3 2026 20:18:17 | 7 |
| r2 | 1 | 2590 | Nov 24 2026 21:29:00 | 8 |
| r1b | 3 | 2591-2593 | Nov 24 2026 21:29:00 | 8 |
| t217d | 5 | 2594-2598 | Nov 24 2026 21:29:00 | 8 |
| r2a | 13 | 2599-2611 | Dec 3 2026 20:18:17 | 7 |
| cyan | 2 | 2612-2627 | Dec 3 2026 20:18:17 | 13 |
| t217s | 2 | 2613-2614 | Nov 24 2026 21:29:00 | 8 |
| t217f | 6 | 2615-2620 | Nov 24 2026 21:29:00 | 8 |
| t217g | 6 | 2621-2626 | Nov 24 2026 21:29:00 | 8 |
| fwc | 6 | 2628-2633 | Dec 3 2026 20:18:17 | 7 |
| pw8d | 13 | 2634-2646 | Dec 3 2026 20:18:17 | 7 |
| fwct | 6 | 2647-2652 | Dec 3 2026 20:18:17 | 7 |
| wogate | 2 | 2653-2669 | Dec 7 2026 23:23:20 | 4 |
| micips | 2 | 2654-2655 | Nov 24 2026 21:29:00 | 8 |
| pw8e | 13 | 2656-2668 | Dec 3 2026 20:18:17 | 7 |
| pw8f | 6 | 2670-2675 | Dec 3 2026 20:18:17 | 7 |
| tr1 | 12 | 2676-2687 | Dec 8 2026 16:14:12 | 7 |
| pw8g | 8 | 2688-2695 | Dec 3 2026 20:18:17 | 7 |
| bc1 | 3 | 2696-2698 | Dec 3 2026 20:18:17 | 7 |
| pw9 | 19 | 2704-2722 | Dec 3 2026 20:18:17 | 7 |
