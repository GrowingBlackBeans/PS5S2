# Batch RT: the memory report thread out alone, read (5 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18).
The whole cache was restored from ws2 before every start. Rules: `batch-rt-rules/BATCH-RT-RULES.md` (sha1 94587af6c674,
frozen before start 1, posted on D2), asked for by Vampinity in the review of #80. Runs:
`runs/GrowingBlackBeans/2026-12-05-runM1RT-*` (12), one sitting. Read with our batch kit; the first batch tested on the
seventh number.

## In short
- **Confirmed.** With `MEMORY_REPORT_THREAD` out (z), the after-black window worst is **214.8-223.7 ms in all four
  starts, against 93.0-96.1 ms in all eight controls, p 0.0020**: the smallest p this design gives, every z start above
  every control. So 9B's after-the-black stall (#80) is this line's, and the correction to batch C's "no harm seen"
  (25 Nov) stands. The line's verdict: **moved, keep on**. It is on in the control and in the play settings, so nothing
  changes.
- **Every window, not only the median** (Vampinity's ask on D2): **173 of 173** of z's 5 s windows after the black had
  a worst frame over 150 ms (44/44, 43/43, 44/44, 42/42). The controls had **5 of 350** (1%; at most 2 in one start).
- **The six numbers: quiet**, as the rules expected.
- **12 of 12 counted.** Every start booted the warm store (80,770 known, 3 own records, Total Pipeline Count 4) with
  the settings as written, and completed. Proof that z took: `EDEN_ENV EDEN_MEMORY_REPORT_THREAD=1` in all eight
  controls and in no z start. 8 of 8 controls eligible (C4's log was cut at the close, after the window: amendment 2
  of batch B). None crashed, none in the fast state.

## The numbers (z: 4 starts, controls: 8; two-sided permutation)
| | z | controls | p |
|---|---|---|---|
| **after-black window worst, ms (the seventh)** | **214.8-223.7** | **93.0-96.1** | **0.0020** |
| graphics refusals | 0-36 | 2-15 | 0.32 |
| largest block at the black, MiB | 1,057-1,275 | 1,093-1,331 | 0.19 |
| s under 16 MiB | 6-40 | 12-48 | 0.57 |
| worst frame after the black, ms | 1,396-5,835 | 1,228-2,571 | 0.10 |
| load, s | 9.5-31.6 | 18.0-24.5 | 0.79 |
| field walk fps | 18.66-19.35 | 18.79-19.45 | 0.88 |
| distinct failed image shapes (beside the refusals) | 0-10 | 1-5 | 0.44 |

Reported, not tested:
- **After the black, fps and the back's busy time per frame:** z 13.2-13.9 fps with 38.9-40.1 ms busy; controls
  13.9-14.1 fps with 36.3-38.6 ms busy. Play after the black is about 0.5 fps slower with the line out, as 9B's n showed.

## An oddity, not a finding
Two z starts loaded in 9.5 and 9.7 s with 0 refusals: about half every control's load (18.0-24.5 s). The other two z
starts were slow (24.7 s, and 31.6 s with 36 refusals). Load isn't moved (p 0.79). Loads under 11 s are uncommon on this route: 41 of
1,324 warm alpha field-route runs in the corpus (about 3%; snapshot 2026-12-05-2). Nothing more yet.

## Sitting 1, not counted
A first sitting earlier the same day loaded the wrong save in all 12 starts: the load screen passed, the field never
appeared, and each start's script stopped waiting for it. No start reached the route, so none counts, and its runs
are not packed. The rules didn't change; sitting 2 ran all 12 in one sitting, as they ask.

## Expected (written before start 1), against what came
"Confirmed, with z at about 215-230 ms on the seventh against about 94, and play after the black about 0.5 fps slower.
The other six numbers: most likely quiet." All three came as written.

## What this can and can't see
As the rules: the gate load on this route, handheld, warm, through the field walk and the minutes after the black.
Not long play, docked play, another firmware, or the picture.
