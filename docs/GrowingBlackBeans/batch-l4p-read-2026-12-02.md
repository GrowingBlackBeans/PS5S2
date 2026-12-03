# Batch L4P: lane 4's six partner units, each alone, read (2 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18)
with the whole cache restored before every start. Rules: `batch-l4p-rules/BATCH-L4P-RULES.md` (sha1 7d8ffc0a68fc),
frozen 1 Dec 20:23 UTC, before start 1. Runs: `runs/GrowingBlackBeans/2026-12-02-runM1L4P-*` (36). The units come
from lane 4's two mixes (`batch-l4-read-2026-11-30.md`, #54) and the singles that left five mix moves open
(`batch-l4s-read-2026-12-01.md`, #55).

## In short
- 36 of 36 ran, all restored and warm, 0 in the fast state, no crash, no hang. **12 of 12 controls counted.**
- **All six units were quiet alone.** No number reached the bar (p < 0.01) in any arm. The closest was a's time under
  16 MiB (p 0.040).
- **None of them carries one of the five open mix moves** (L4 q, L4 s, L4B d, e, g). Those stay open. The rules don't
  say what each one is; our guess, not the rules', is two units together or a false move, and the all-quiet-off batch
  (9b) is where a pair would show.
- This batch says nothing about placement: wide affinity was never its partner (placement is in L4 r / L4B b, wide
  affinity in L4 t / L4B e).
- Nothing is adopted or removed: phase 4 explains the control. Quiet here is no reason to switch any of the six off
  (see "What this can and can't see").

## Proof the arms took
Every arm's env was the control's less its unit (the kit's settings check, from the heap.log echo). Each unit's own
line was in all 12 controls and in none of its arm's 4 starts:
- a: the gate's boot line;
- d: the list-write line;
- e: the every-1,024 line;
- f: IR free at runtime;
- g: wide affinity.

b has no line of its own, so its proof is heap.log's `EDEN_ENV EDEN_UP_KEEP_BOOT_PIPELINES=1` echo: present in 12 of
12 controls and absent in 4 of 4 arm starts. That gives b "no harm seen", the best quiet verdict the rules allow it.
But the route never put b to work: every one of the 36 starts logs `evicted 0` in its runtime pipeline lines, so
"not exercised" describes it better.

What each unit stops doing, counted beside the tries (reported, not tested):
- a: 1 build waited at the gate in every control, 0 in the arm;
- e: the driver cache was written 2 times in play in 11 controls (1 in one), 0 in the arm;
- f: 6 play builds freed their IR early in every control, 0 in the arm.

So each unit was acting, and taking it out changed nothing the six numbers see.

## Per unit (each alone: 4 starts v 12 controls, two-sided permutation, moved at p < 0.01)
The smallest two-sided p with 4 v 12 is 1/1820, about 0.0005. Medians are arm v controls.

| Unit | Mix move it was a candidate for | Call | Nearest number (arm v controls) |
|---|---|---|---|
| a memory gate (3 lines) | L4 q: refusals, worst after the black | quiet | s under 16 MiB 16-18 v 10-46 (p 0.040); refusals 3-11 v 0-26 (p 0.75) |
| b keep boot pipelines (2 lines) | L4 s: refusals, at the black, load | no harm seen (not exercised: evicted 0 in 36 of 36) | worst after the black 1,256-5,052 v 1,220-4,253 ms (p 0.13); at the black 1,081 v 1,175 MiB median (p 0.31) |
| d first-start list write | L4B d: at the black | quiet | worst after the black (p 0.15); walk 18.68-19.10 v 18.61-19.64 fps (p 0.19) |
| e driver cache every | L4B d: at the black | quiet | s under 16 MiB 8-26 v 10-46 (p 0.14); at the black (p 0.40) |
| f IR free at runtime | L4B e: at the black | quiet | walk 19.26-19.53 v 18.61-19.64 fps (p 0.10); at the black (p 0.39) |
| g wide affinity | L4B e: at the black | quiet | at the black 1,148-1,395 v 992-1,364 MiB (p 0.27); walk (p 0.86) |

Control medians: refusals 7.5, at the black 1,175 MiB, 28 s under 16 MiB, worst after the black 1,616 ms, load 20.7 s,
field walk 19.22 fps, distinct failed shapes 3.5.

## Against what we expected (written before start 1)
- **a, b, d, e, g came out as expected.**
  - a was expected to do little, since the gate barely acts on this route.
  - d was expected to do nothing in play.
  - e and g were expected to do little at the black.
- **b was the likeliest to carry a move (L4 s's), and it didn't.** Boot pipelines evicted before use would show as
  more refusals or a longer load. Neither moved: refusals had a median of 5 against 7.5, and the load 21.8 s against
  20.7 s. No pipeline was evicted in any start, though, so the route never tested it.
- **f's up to ~240 MiB of IR held near 78 s didn't show at the black, about 70 s later.** So the pool doesn't keep what
  it grew there, at least not at a size 4 v 12 can see.

## Where lane 4 stands
- **Moved alone (L4S):**
  - placement: field walk -1.3 fps;
  - JIT_DISPATCH_BITS: time under 16 MiB doubles;
  - UP_STALE_TARGETS: ~180 MiB at the black.
- **Quiet alone:**
  - L4S's five: POLL_BACKOFF, SHORT_COLLECT, OOM_SPARE, MESA cache max, PUT_NEW;
  - this batch's six.
- **Quiet twice in the mixes:** ZLIB_LEVEL, AREA_BUDGET, FAST_LOOKUP, LATE_DEREFS, JIT_CACHE_MIB.
- **Explained without a start:**
  - TRANSCODE_WAIT (quiet alone);
  - SHADER_REMOVAL_REFRESH (can't act on this route);
  - the drain at exit (never printed);
  - DYNAMIC_FPS (a hold: the walk stalls without it).
- **Open:** the five mix moves above. No single unit in their groups carries any of them.

With this, **lane 4 has no single-unit start left.** The five open moves go to 9b.

## Short loads
Two arm starts loaded fast: E3 in 8.1 s and A3 in 10.7 s, against a control low of 11.2 s. L7W had four, spread over three
arms, and L4S had a control at 11.4 s, so the route can give a short load in any arm. They're reported, not called.

## What this can and can't see
Identical controls give a false move on one of the six numbers in about 3-4% of arms, so a batch of six arms shows one
about one time in five. A quiet unit here means its effect, if it has one, is under what 4 against 12 sees on this
route: handheld, from a warm start, through the gate load and the field walk. It says nothing about long play, docked
play, other firmware, or the picture.

The memory units (a the gate, b keep boot, f IR free) never acted indoors on this route, and indoors (a shop) is where
memory pressure now shows. So nothing here is a reason to remove any of the six from the play settings: all six stay
on in v4.0b, and any removal from those settings goes to Vampinity first.

## Changed after review (3 Dec)
From Vampinity's review of #58: the placement line is withdrawn (wide affinity was never its partner); the either/or for
the open mix moves is marked as ours, not the rules'; b is described as not exercised; the short loads are E3 and A3
(the values were right); and the paragraph above on removal was added.
