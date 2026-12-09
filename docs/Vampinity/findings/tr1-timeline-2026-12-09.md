# Where a field-walk frame goes: two 30 s timelines from the trace build

*9 Dec 2026. Runs run2677 (VA1) and run2678 (VM1) of kit tr1, this PR. One start each, so this is a description, not a
comparison and not a verdict.*

T191bsqWt is T191bsqW plus log-only trace switches (GBB's 0922 vitals and timeline, our back counts). With
`EDEN_GBB_TIMELINE=80,30` a start writes every present, front wait, back batch, guest syncpoint increment and fence pop
for 30 s, here from 80 s after the first present (inside the field walk). The file has no GPU events: GPU time is only in
the vitals lines of `eden_log.txt`. Read with our own reader of the GBBTL1 format (taken from 0922's writer code), `tools/Vampinity/timeline/tl_read.py`;
the two files are in the run folders as `gbb-timeline-293.bin.gz` (run2677, VA1) and `gbb-timeline-295.bin.gz` (run2678, VM1).

Base PS5, docked, 1x, firmware 12.40, the test copy of the warm store (reused), our short gate walk (lk). **Both timelines come from verify
starts, not plain ones:** VA1 also has `EDEN_UP_L1028_DMA_WAIT` with its verify, VM1 `EDEN_UP_DMA_MISS_WAIT` with its
verify (both verified with 0 differences), so these are frames with a wait switch and its checks on, on the live play env
(v4.0d) plus the trace lines.

## Per frame (from one present to the next), median / p90 / max, ms

| | VA1 (523 frames, 17.46 fps) | VM1 (537 frames, 17.93 fps) |
|---|---|---|
| frame time | 50.7 / 74.4 / 91.5 | 50.3 / 72.7 / 89.8 |
| present wait (the frame's fence) | 45.5 / 49.6 / 64.4 | 45.6 / 49.8 / 62.8 |
| front waits on the back | 18.6 / 22.6 / 37.8 | 18.1 / 22.1 / 27.5 |
| back recording (busy) | 29.9 / 34.8 / 50.1 | 29.7 / 34.6 / 39.4 |
| fence pop waits | 31.5 / 35.2 / 45.0 | 32.3 / 35.4 / 44.1 |
| shaders built | 0 | 0 |

Per frame also: about 540 front waits, 27 guest syncpoint increments and about 138,000 ring words.

## What it shows

- The present waits on the frame's fence for most of the frame: 80-83% of the 30 s. (The rows are per-thread times that
  overlap: present wait, front waits and back recording don't add up to the frame time.)
- The back records for about 30 ms of each 50 ms frame; the front spends about 18 ms of it waiting on the back.
- No shaders were built in either window, so the slow frames aren't shader builds.

## Not covered

- GPU time per frame (not in the timeline; the vitals lines give it per second).
- Any other place than this 30 s of the field walk, handheld, or another build.
- The trace's own cost: the one start with every trace switch off ran 17.6 fps and the three traced controls 18.3 (median of 18.0, 18.4 and 18.3; #96 said 18.2, their mean). One
  start against three can't rule out a small cost; and the timeline itself records only 30 s of each start.
