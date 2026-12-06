# The town-fade junk shows up in control starts too

*5 Dec 2026. From the 4 Dec recordings, checked clip by clip and frame by frame on 5 Dec. It adds to
[town-fade-flash.md](town-fade-flash.md) and changes one of its counts (see the end).*

The broken frames as the town loads are not caused by the switch we were testing that afternoon. They show up just as
often in the control starts, which do not have that switch change.

## The starts

All of them ran on T191bsqW, on 4 Dec in the afternoon, on a console that had been on for a long session. Each one walks
the field into the town (a 300 s route).

| Set | What changes | Starts | Junk at the town fade |
|---|---|---|---|
| Arm (MAX_RESOLUTION off) | the test switch | run2557, 2559, 2561 | **2 of 3**: run2559, run2561 (run2557 flagged, not counted) |
| Control, same sitting (MAX_RESOLUTION on) | nothing | run2558, 2560, 2562 | **1 of 3**: run2560 |
| Control, the owner's play settings (v4.0d) | nothing | run2565, 2566, 2567 | **1 of 3**: run2565 |

**Controls: 2 of 6. Arm: 2 of 3.** At this n that is no difference anyone can call. What it does show is that junk
happens without the arm's change.

## What each one looks like

- **run2560 (control):** for about 1.5 s of the fade-in, the picture breaks into tiled pieces of the town over black.
  Then comes one pink/green frame (189.33 s).
- **run2565 (control):** right after the load black ends, the world goes black for about a third of a second (194.58 to
  194.92 s). Only the companion's light still shows.
- **run2559 (arm):** one black frame with scattered bits, during the walk into the town.
- **run2561 (arm):** three black dropouts in the town (229.0, 231.9 and 235.7 s, 1 to 2 s each; the HUD stays on),
  then a frame of block garbage at about 238.7 s.
- **run2557 (arm), not counted:** a single flat grey frame as the picture comes back after the load. It does not look
  like the others, so it is flagged and left out of the counts.

| | |
|---|---|
| Control run2560: tiled garbage over the fade | ![](img/controls-run2560-tiled-garbage.png) |
| Control run2565: black dropout after the load | ![](img/controls-run2565-black-dropout.png) |
| Arm run2559: black frame with bits | ![](img/arm-run2559-black-with-bits.png) |
| Arm run2561: block garbage in the town | ![](img/arm-run2561-block-garbage.png) |

## What this changes

- **Junk in the controls:** a fair test of any switch against this junk has to expect it in the controls too. One junk
  start in an arm is not a signal.
- **town-fade-flash.md count:** its "MAX_RESOLUTION off = 3 of 3" becomes **2 of 3 counted, plus one flagged**
  (run2557). Its conclusion stays the same: MAX_RESOLUTION is not the cause.
- **Still open:** whether the build or the session length drives it. The next comparison (both builds on a console that
  has been on a long time) is written to expect junk in both.

## How it was checked

- Every event has a short clip, real speed and 4x slower. Each recording also has a field-load clip and a low-res
  overview clip.
- All 30 contact sheets were opened by eye.
- junk_detect (the scene-change reader) flagged run2557, 2559, 2560 and 2561. The black dropouts in run2561 and run2565
  were found by the black-frame check and confirmed by eye.
- The full recordings were deleted after the check. The clips are kept.
