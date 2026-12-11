# 6b: the two AV1 lines and the movies (runs 2723-2745, 9-10 Dec 2026)

> **Base: OFF the control's base (MEASURING.md §1a).** Every start ran on T191bsqW (01.219.028, Dec 3 2026 20:18:17)
> with the v4.0d play env (the control env + 7 play lines), not on the alpha T186 + the control env. The numbers hold for
> that build only: this informs, but it can't close a roadmap item, settle a switch or count toward phase 4.

Lane 6b asks whether the two AV1 decoder lines in the play env change how the game's movies play:
`EDEN_NX2_AV1_THREADS=8` and `EDEN_NX2_AV1_FRAME_DELAY=4`.

- **Arms:** c = both on, as in play. t = THREADS removed. f = FRAME_DELAY removed.
- **Build:** T191bsqW with the v4.0d play env, base PS5, docked, 1x.
- **Route:** the first-start opening (route-v10e, 1,000 s cap).
- **Each sitting:** one arm. A warm-up start (t1) builds the arm's own route-warm store on an empty cache, then the measured
  starts (t2, t3) run on it.
- **The measure, written before the runs:** movie 2's body, C+5 to C+150 s. It records decode fps, late-dropped frames, and
  the worst 5 s frame line.
- **The second figure:** movie 1, the 27.6 s clip that plays while the game is still loading. It is kept apart and never pooled.

## Answer first
- **In these starts, removing either line made no visible change to the movie that counts.** All 11 counted starts decode movie 2 at its own 59.9 fps.
  Late drops are 13-22 of about 9,240 frames (0.25% at most), and the worst 5 s lines sit at 38-76 ms in every arm.
- **In these 3 f and 4 c starts, every f start dropped a few more late frames than every c start:** 18, 21 and 22 against 13-16. That is 4-7 frames over 145 s.
  Body fps is 59.87 against 59.90.
- **t's shift is smaller and overlaps c:** 15-19 against 13-16.
- **No verdict.** 6b has no pre-registered test across arms, so the p-values below are information only.
- f has 3 counted starts, not 4. Its fourth runs in a short sitting, and this PR will get it as a follow-up commit.

## The counted starts (movie 2, the main read)

| arm | n | decode fps | late dropped, median (range) | worst 5 s line ms, median (range) | body fps |
|---|---|---|---|---|---|
| c (both on) | 4 | 59.9 | 14.5 (13-16) | 62.15 (44.1-64.6) | 59.89-59.91 |
| t (THREADS removed) | 4 | 59.9 | 18 (15-19) | 55.1 (38.2-75.8) | 59.88-59.92 |
| f (FRAME_DELAY removed) | 3 | 59.9 | 21 (18-22) | 64.3 (57.4-68.5) | 59.86-59.88 |

Per start:

| arm | runs (late dropped / worst ms) |
|---|---|
| c | 2730 (15 / 60.2), 2731 (14 / 64.1), 2739 (16 / 64.6), 2740 (13 / 44.1) |
| t | 2733 (19 / 38.2), 2734 (17 / 64.2), 2742 (15 / 75.8), 2743 (19 / 46.0) |
| f | 2736 (18 / 64.3), 2737 (21 / 68.5), 2745 (22 / 57.4) |

Exact two-sided permutation tests on the difference of means. These are information only, not pre-registered.

| comparison | late dropped | worst 5 s line | body fps | splits |
|---|---|---|---|---|
| t vs c | p 0.086 | p 0.857 | p 0.657 | 70 |
| f vs c | p 0.029 | p 0.514 | p 0.029 | 35 |

f's 0.029 is 1 in 35, the smallest p a 3-against-4 split can give: every f start lies on one side of every c start. The
size is what stays small: a few frames in 9,240, with the decode rate unchanged.

## Movie 1 (the second figure, never pooled)
- Over the 17 starts of v10e, v10e2 and v10e4, movie 1's body decodes at 44-57 fps with 28-451 late drops. That rate is
  lower because the game is still loading while it plays.
- It swings as much between two starts of the same arm as between arms, so it can't separate them.
- The 95-346 ms worst frames seen in these runs come from movie 1. Movie 2's worst 5 s line is 38-76 ms in every start.

## What is not counted, and why

| runs | kit | why |
|---|---|---|
| 2723, 2725, 2727, 2729, 2732, 2735, 2738, 2741, 2744 | all | the warm-up start of each sitting: it builds the arm's store |
| 2724, 2726, 2728 | v10d | the kit's store gate read the boot line ("new, 0 pipelines") and missed the later "reused" line, so it stopped each arm after t2: an error in the kit's own gate (the app reused the store). 2728 also stopped before movie 2. |

Each run folder's NOTE.md and declared.json give its numbers, and say why it is not counted where it isn't.

## Sittings
- **v10d (9 Dec evening):** c, t, f, two starts each, none counted (the store gate bug above).
- **v10e (9-10 Dec night):** c, t, f, three starts each, all proven.
- **v10e2 (10 Dec night):** c only. The kit's free-disk check stopped t before its warm-up.
- **v10e4 (10 Dec morning):** t (3 starts); f (2 starts). f stopped after f-t2 because the console was needed.
