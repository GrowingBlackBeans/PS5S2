# Batch L5: lane 5's two store mixes and a store control, read (7 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18).
The whole cache was restored before every start: controls from ws2, each arm from its own store copy. Rules:
`batch-l5-rules/BATCH-L5-RULES.md` (sha1 4c50473dc6af, frozen before start 1, posted on D2 on 7 Dec). Runs:
`runs/GrowingBlackBeans/2026-12-07-runM1L5-*` (32), one sitting of 378 minutes. Read with our batch kit.

## In short
- **Both mixes moved against the store control s.** By the rules, each is now split line by line (a single per line,
  each on its own title-built store, with s again): batch L5S, six sittings from tonight, rules frozen before its first
  start. Nothing changes in the play settings.
- **m, the memory mix (6 lines out), moved hard on five of the seven numbers**, every one at p 0.0020, the smallest
  this design gives, and every m start outside every s start: more refusals, about 250 MiB less room at the black (medians), 3-9
  times the time under 16 MiB, worst stalls of 6-12 s instead of 1-2, and loads of 31-34 s. The field walk didn't move.
  Out was worse on every number that moved: these lines do work on this route.
- **r, the runtime mix (5 lines out), moved a little:** the field walk about 0.3 fps slower (p 0.0061) and the window
  after the black about 3 ms worse (p 0.0040). After the black, play ran about 0.5 fps slower (reported).
- **s, the store control, was quiet against the controls** on all seven. A store built at the title boots like ws2 on
  this route; we had expected it to differ.
- **32 of 32 counted.** Every start booted its own store exactly as its proof start did, with the settings as written,
  and completed. Proof the arms took: the arm's first line echoed in all 16 controls and in no start of that arm. 16 of
  16 controls eligible. No crash, no start in the fast state.

## m against s (m: 4 starts, s: 8; two-sided permutation)
| | m | s | p |
|---|---|---|---|
| **graphics refusals** | **27-44** | **0-14** | **0.0020** |
| **largest block at the black, MiB** | **835-1,057** | **1,106-1,347** | **0.0020** |
| **s under 16 MiB** | **60-210** | **20-32** | **0.0020** |
| **worst frame after the black, ms** | **6,040-12,112** | **1,101-2,390** | **0.0020** |
| **load, s** | **31.2-34.2** | **9.6-25.2** | **0.0020** |
| field walk fps | 18.78-19.13 | 18.69-19.33 | 0.22 |
| after-black window worst, ms | 94.8-96.8 | 93.0-96.6 | 0.10 |
| distinct failed image shapes (beside the refusals) | 9-15 | 0-6 | 0.0020 |

The failed shapes moved with the refusals, so this is memory moved, not retries moved.

## r against s (r: 4 starts, s: 8)
| | r | s | p |
|---|---|---|---|
| graphics refusals | 2-20 | 0-14 | 0.37 |
| largest block at the black, MiB | 1,013-1,193 | 1,106-1,347 | 0.042 |
| s under 16 MiB | 24-42 | 20-32 | 0.31 |
| worst frame after the black, ms | 1,279-5,284 | 1,101-2,390 | 0.040 |
| load, s | 12.1-28.9 | 9.6-25.2 | 0.58 |
| **field walk fps** | **18.47-18.95** | **18.69-19.33** | **0.0061** |
| **after-black window worst, ms** | **96.4-99.6** | **93.0-96.6** | **0.0040** |
| distinct failed image shapes | 1-8 | 0-6 | 0.29 |

Reported, not tested: after the black, r ran 13.4-13.8 fps against the controls' 14.0-14.2, with the back about as busy.

## s against the controls (s: 8 starts, controls: 16)
Quiet on all seven: the lowest p was the block at the black (s 1,106-1,347 MiB, controls 925-1,292, p 0.055). Against
the controls, m and r show the same moves as against s (reported, not tested, since they carry the store as well).

## Expected (written before start 1), against what came
- "m: the likeliest to move; most likely the room at the black and the time under 16 MiB move." Both came, and three
  more numbers with them.
- "r: quiet or slower." Slower came, on the walk and the window after the black.
- "s: more likely than not moved against the controls, slower." Wrong: s was quiet.

## What it means
Each mix holds at least one line that earns its keep, or the lines only work together. The split says which. Our
estimate before L5S (not measured): one or two of m's three cache sizes (stream ring, scratch keep, transcode keep)
carry most of m; r's move is small enough that its five singles may each be quiet.

## What this can and can't see
As the rules: the gate load on this route, handheld, warm from each arm's own title-built store, through the field walk
and the minutes after the black. Not the picture, long play, docked play, another firmware, or a store built in play.
