# The W gate, 25 and 26 Nov 2026: T191 + v4.0b (P) against T217 + waveydude's depth recheck (W), 6 pairs (runs 2483 to 2494)

The W gate: does waveydude's depth recheck hold up against the play build and settings? P = T191 with v4.0b; W = T217 with v4.0b plus the recheck. 12 run folders (runs 2483 to 2494); 12 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x; docked unless the table's route is GBB's field script
  (batch D's handheld runs). Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md. Starts that the reads used with a caveat (for example a
  false inside mark) stay "yes", with the caveat in the result.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment: several kits
  ran with the picture covered or did not judge it.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start; where a start later threw
  the store away, the result line says so.
- **Route:** the standard route with a later END (`route-wg-town-long.txt`): the field, the big load, the town walk
  and a stand of about 22 minutes. Docked.
- **Arms:** P = T191 + play settings v4.0b + `EDEN_TEST_DISCARD_SAVE=1` (store prep_5093ab9e). W = T217 + the same +
  `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1` (so W keeps using prep_c7869791) + `EDEN_UP_DEPTH_FEEDBACK_RECHECK=1`.
- **Loads:** load 1 on 25 Nov (P1 W1 | W2 P2); load 2 from 25 to 26 Nov (P1 W1 | W2 P2 | W3 P3 | P4 W4),
  same kit and rule. Pair numbers restart in load 2.
- The on-screen panel that covered the earlier kits' recordings was closed for both loads; the kit checks for it
  from a still before each start.
- **Builds in this batch:** T191, T217.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2483 | wg | P1, load 1 (T191, play settings v4.0b) | T191 | town, long stand | script end (1568 s) | clean | yes |
| 2484 | wg | W1, load 1 (T217 + EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 + EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1) | T217 | town, long stand | script end (1554 s) | clean | yes |
| 2485 | wg | W2, load 1 (T217 + EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 + EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1) | T217 | town, long stand | script end (1550 s) | clean | yes |
| 2486 | wg | P2, load 1 (T191, play settings v4.0b) | T191 | town, long stand | script end (1574 s) | glitch: one broken picture | yes |
| 2487 | wg | P1, load 2 (T191, play settings v4.0b) | T191 | town, long stand | script end (1566 s) | glitch: one broken picture | yes |
| 2488 | wg | W1, load 2 (T217 + EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 + EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1) | T217 | town, long stand | script end (1554 s) | clean | yes |
| 2489 | wg | W2, load 2 (T217 + EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 + EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1) | T217 | town, long stand | script end (1565 s) | glitch: tiled picture at the arrival | yes |
| 2490 | wg | P2, load 2 (T191, play settings v4.0b) | T191 | town, long stand | script end (1561 s) | glitch: tiled picture at the arrival | yes |
| 2491 | wg | W3, load 2 (T217 + EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 + EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1) | T217 | town, long stand | script end (1558 s) | clean | yes |
| 2492 | wg | P3, load 2 (T191, play settings v4.0b) | T191 | town, long stand | script end (1560 s) | clean | yes |
| 2493 | wg | P4, load 2 (T191, play settings v4.0b) | T191 | town, long stand | script end (1563 s) | glitch: tiled picture at the arrival | yes |
| 2494 | wg | W4, load 2 (T217 + EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 + EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1) | T217 | town, long stand | script end (1554 s) | glitch: one broken picture | yes |

## What each kit tested, and what it showed

**Word, both loads: "W PASSES THE GATE (the log legs)"**, by the kit's rule fixed before load 1, run unchanged. W was
faster in all 6 pairs: town, fixed window, +28 to +37 % (median +31 %); 3 pairs with P first and 3 with W first. All
12 starts ended clean, 0 Hang watch, and the 22-minute stand did not wear down (last long window against the first:
-2 to +2 % in all 12).

Broken pictures came in both arms: three of one kind over 12 starts, each with squeeze lines and a slow stretch
(load 1 P2 at +264.2, load 2 P1 at +163.35 and W4 at +228.35): 2 of 6 P, 1 of 6 W. A tiled sky-and-land picture at the
arrival showed in 3 starts (2 P, 1 W). Leads against W that stay open: GPU submissions of 400 ms or more in 4 of 6 W
starts and 0 of 6 P (all under 1,000 ms, none with a long frame), and squeeze lines from +80 s in 3 of 6 W against 2
of 6 P.

## What it does not show

- Whether the gain is W or the T192 to T217 changes: P is T191 and W is T217, and no T217-without-W start ran here.
- How often rare things happen (crashes, 1 s stalls, broken pictures) from 12 starts; play beyond the town; handheld.
- The picture was checked frame by frame at the desk; a person watching the clips at real speed is still to come.
- This is a gate, not a play change: the play settings stay as they are.

## Where the verdicts come from

The kit's read of each load against its frozen rule, with a second, sceptical read, as published in our 25 and 26 Nov
report-backs (where the reads differed, the second read wins). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
