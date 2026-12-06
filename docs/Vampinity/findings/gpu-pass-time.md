# GPU_PASS_TIME — the numbers

*5 Dec 2026. Every number is from our 2 Dec desk read of the field-load kit's logs (runs in the 30 Nov-3 Dec runs pull
request). No judgement on play settings. This closes the "I'll share the numbers" note from
discussion 7.*

## What it does

`EDEN_UP_GPU_PASS_TIME=1` logs GPU time in 5-second ticks to heap.log, in total and per pass bucket, with a frame count so it can be
put per frame. It is log-only: it
never changes behaviour. It lets us split each frame into GPU time and
non-GPU (CPU/wait) time.

## The numbers (field-load kit, run2518-2523)

Each frame splits into GPU ms and non-GPU ms. In the field load, the **GPU time per frame is no higher than in the
steady field after it**; what grows is the non-GPU time.

- **Steady field (ticks 45-75 s after the black):** ~75-76 ms/frame, of which GPU ~50-51 ms and non-GPU ~24-25 ms.
- **In the load,** GPU ms/frame stays in a similar band while the frame mean rises — examples of GPU ms/frame per load
  tick: run2518 28/48/51/26/38; run2520 66/51/39/24/51; run2522 79/48/40/24/46; run2521 7/49/52/26/39. The non-GPU
  ms/frame is what climbs (e.g. run2518 59/51/41/40/45; run2522 101/48/65/63/49).
- **GPU busy share:** in the load, single ticks 9-58 % of wall, run means 42-45 %; in the steady field 67-70 %. (The
  GPU is *less* busy while frames are slowest.)
- **Correlation across all 76 load ticks:** frame mean with GPU ms/frame r = 0.54; with non-GPU ms/frame r = 0.89.
- **Draws are unchanged:** about 2,500 draws a frame in the load and in the steady field. The load frame is the same
  picture plus roughly 15-45 ms of other (non-GPU) work on most ticks, up to about 75 ms in the first.

## Read

The logs point away from the GPU as the field load's limit: per-frame GPU time matches the steady field, GPU busy share is lower
while frames are slowest, and the frame mean tracks the non-GPU time far more than the GPU time (r 0.89 vs 0.54).

## Caveats

n = 6 starts, desk read of the logs. The 5-second GPU ticks carry no clock, so they were aligned to the frame lines by
matching frame counts (offset was the same in all six, error under two frames per tick). An earlier draft said "GPU
33-57 % busy in the load"; that was corrected to the single-tick 9-58 % / run-mean 42-45 % figures above. This is a lead
from six runs, not a settings verdict.
