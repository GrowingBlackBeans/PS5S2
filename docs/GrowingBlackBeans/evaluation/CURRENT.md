# The current assessment (a)

**State: cycle 1, 4 Dec 2026.**
- Snapshot 2026-12-04-3: 2,014 distinct runs, GHB 9fe40ae, keyed by path.
- Joined from Claude's and Fable B's speed, smooth and stable reads (`cycles/cycle-1/join/`).
- Compared with Fable A's sealed holistic read: **88% aligned** (10 agree, 3 partly, 0 disagree, of 13 matched;
  `cycles/cycle-1/compare/COMPARISON.md`).
- The cycle-0 version of this file is `cycles/cycle-1/CURRENT.before-cycle-1.md`.

Unless marked, figures are for **the alpha T186, handheld, firmware 13.60, warm shader store.** They're medians of
run medians.

## Holistic: the player's experience
| Place | Speed | Smooth | Stable |
|---|---|---|---|
| Standing (Kokiri stops, village) | 18-30 fps; a relay | even: no 100 ms frame | safe: hundreds of MiB free, no refusals |
| The field walk | 18.4 fps (54 ms) | **stutters:** ~30% of 5 s windows spike (median 315 ms, 90th percentile 1.8 s), at fixed spots, with shaders built in play | safe: ~1.2 GB largest block |
| The load at the black | 21 s warm, ~157 s cold | worst frame ~1.8 s warm, ~30 s cold | **the danger point:** largest block ~1.2 GB → 0 in ~22 s in nearly every run; crashes here follow refusals by the hundred |
| After the black | 14.0 fps (71 ms); the GPU over budget | a rough minute (~40% of windows hitch), then even-slow; long stalls where the largest block is under 16 MiB | at the wall (~35 MiB) for the rest of the run; a second crash kind ~3 min in, one address, no refusals |

**Which parts are under tension:**
- the relay of job 2 (the game waits on the graphics side; the back and the GPU take turns) for speed, everywhere;
- pipelines built in play for smoothness on the walk;
- **the pool** at the black and after, for stability and smoothness;
- the PS5's GPU after the black;
- seam B under frame-ahead: hitches and flashes, the flashes unmeasured.

**How the qualities trade:**
- **Memory doesn't lower steady speed, but it costs smoothness and load time.** At the black, the pool running out,
  the long load and the stalls are one event.
- **The driver and shader caches link all three:** a cold cache costs ~5 fps on the walk, half-second stalls and a
  7× load.
- **Full wait costs about a fifth of the speed** against frame-ahead (18-20% at the same Kokiri stops in older builds).
  What it buys in correctness can't be weighed from the corpus.

## Speed
| Claim | Scope | Label |
|---|---|---|
| The frame is a relay: game ~11 ms (walk) / ~16 (after the black), then a present wait of ~44 / ~55 ms; the back ~30 / ~37 ms and the GPU ~30 / ~41 ms busy, ~55% each, mostly in turn | 484 alpha field-route runs | measured |
| Every alpha play window is "heavy": the graphics side paces, never the game | all alpha places | measured |
| Frame time follows the game's drawing demand: the back ~0.2 ms per thousand command words in every place, flat since early builds | alpha | measured (Fable A, Fable B) |
| Inside the graphics side, the front waits on the back ~37% of its time, about two thirds at shared-memory (seam B) sites | I1, 4 runs | measured, thin |
| The GPU alone exceeds the 30 fps budget only after the black: ~42 ms a frame, by `EDEN_GPU_TIME` and the pass timer alike (corrected after review of #64: the "35 ms by the pass timer" was the reader's window taking in the load) | alpha | measured |
| Frame-ahead: +18-20% at the Kokiri stops, +12% on the walk, nothing after the black; the back becomes the limit (82-87% busy) | era C, few runs, other builds | measured |
| A cold driver cache costs ~5 fps on the walk and nothing after the black | alpha cold | measured |
| The emulator's separate GPU jobs are ~6-9% of GPU time; its cost inside passes is unknown | I1, 4 runs | thin |

## Smooth
| Claim | Scope | Label |
|---|---|---|
| Standing still, no hitches | alpha stops and village | measured |
| The walk stutters at fixed spots: ~30% spike windows, ~22% with a frame of 250 ms or more, ~8.5% with one of 500 ms or more | 484 alpha runs | measured |
| The walk's spikes come with shaders built in play, even warm; a build after the load costs far more | alpha | measured coincidence; the cause inferred |
| On firmware 12.40 the walk doesn't stutter and builds no shaders (7 alpha, 28 B runs); console and cache differ too | 12.40 against 13.60 | measured; the cause suspected |
| After the black: a rough minute, then even; long stalls where the largest block is under 16 MiB (32% of those windows hitch against 11-14%) | alpha | measured |
| The 1% low of a 5 s window is its worst frame; it may sit one screen refresh above the mean frame | alpha | measured / suspected |
| eglog's hitch cause rule names no cause under full wait, and windows with a frame of 500 ms or more are hidden from it | STK | measured (to fix) |

## Stable
| Claim | Scope | Label |
|---|---|---|
| Stock settings don't crash on the field route (warm controls); the alpha's ~9 crashes or freezes in ~520 starts are in test arms | alpha field route | measured |
| Two crash kinds: at the load's low point after 955-1,715 refusals (a game CPU thread), and ~3 min after the black at one address, with no refusals (pipeline builder or back) | alpha | measured; the second as one defect suspected |
| Crashes follow refusals, not the minimum block (nearly every run has a minimum of 0) | alpha field route | measured |
| The wall is at that load: other alpha routes keep hundreds of MiB free | alpha | measured |
| What's left at the wall is broken up, not used up | alpha | inferred |
| Docked 15-18 Nov builds crash in ~25% of starts; the 28 Nov build on firmware 9.40 behaves like a cold alpha | era B | measured |
| Long hand-played alpha sessions sit at the wall; one (runPlay7 of **22 Nov**) crashed ~50 min in with a JIT fault. *(Corrected at the 4 Dec close: cycle 1 dated this crash 4 Dec; today's runPlay7 has no logs on disk, and the crash is the 22 Nov session's, which has the same name.)* | alpha hand play | measured, few |

## Open questions this file carries
1. **How long a session lasts before it fails:** the biggest unknown. Nearly every run is a scripted 8 minutes.
2. **Is firmware the cause of the walk's shader builds** (12.40 against 13.60), or the console or the cache?
3. **The second crash kind's defect** (one address, no refusals).
4. ~~After the black: 41 against 35 ms~~ **Closed after review of #64:** both timers give ~42 ms on the scorer's window; the 35 was the reader's window, which took in the load.
5. **Seam A, and the back's five steps:** silent on the alpha.
6. **Flashes and game speed across the corpus.**
7. **What frame-ahead costs in correctness on the alpha.** Its first log is our (GrowingBlackBeans's) 5 Dec hand-played test env with frame-ahead on: a test env, not the
   play settings (the play env, v4.0, has frame-ahead off).
