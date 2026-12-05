# Depth feedback on T211, 24 and 25 Nov 2026: V, W and X against control (DFB), then K against W (KW) (runs 2408 to 2432, 2468 to 2479)

Depth feedback starts on T211: our depth port 1370 (V), waveydude's recheck from PR 34 (W) and both (X), against a control with the flash counter on. 37 run folders (runs 2408 to 2432, 2468 to 2479); 37 counted. Each folder holds the logs as they came off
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
- **Route:** the standard route (works-run1397), docked, 1,200 s cap; every start reused prep_c7869791 (78,757 to
  78,758 pipelines) with `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1` and exactly one SKIP_RUNTIME line.
- **Arms:** K = T209's entry control + `EDEN_UP_FLASH_COUNT=1`; V = K + `EDEN_UP_L2357_FEEDBACK_VIEWS=1`;
  W = K + `EDEN_UP_DEPTH_FEEDBACK_RECHECK=1`; X = K + both. In KW the K starts have the counter and the W starts add
  the recheck only (as `arm_lines` shows).
- **Order:** DFB ran E0, then 6 whole rounds in a balanced order (k1 v1 x1 w1 | v2 w2 k2 x2 | w3 x3 v3 k3 | x4 k4 w4 v4 |
  k5 v5 x5 w5 | v6 w6 k6 x6). KW ran 6 pairs, K first in every pair.
- **"The town spot"** is the stall moment from 23 Nov where townspeople pass close to the camera; "squeeze lines" are
  the log's GPU memory squeeze lines.
- **Builds in this batch:** T211.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2408 | dfb | E0 (entry, plain) | T211 | standard | script end (526 s) | clean | yes |
| 2409 | dfb | K1 (control + EDEN_UP_FLASH_COUNT=1) | T211 | standard | script end (518 s) | clean | yes |
| 2410 | dfb | V1 (+ EDEN_UP_L2357_FEEDBACK_VIEWS=1 (our depth port 1370)) | T211 | standard | script end (511 s) | stall at the town spot | yes |
| 2411 | dfb | X1 (+ both) | T211 | standard | script end (513 s) | clean | yes |
| 2412 | dfb | W1 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 (waveydude's recheck, PR 34)) | T211 | standard | script end (512 s) | clean | yes |
| 2413 | dfb | V2 (+ EDEN_UP_L2357_FEEDBACK_VIEWS=1 (our depth port 1370)) | T211 | standard | script end (511 s) | stall at the town spot | yes |
| 2414 | dfb | W2 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 (waveydude's recheck, PR 34)) | T211 | standard | script end (514 s) | clean | yes |
| 2415 | dfb | K2 (control + EDEN_UP_FLASH_COUNT=1) | T211 | standard | script end (519 s) | clean | yes |
| 2416 | dfb | X2 (+ both) | T211 | standard | script end (512 s) | clean | yes |
| 2417 | dfb | W3 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 (waveydude's recheck, PR 34)) | T211 | standard | script end (509 s) | clean | yes |
| 2418 | dfb | X3 (+ both) | T211 | standard | script end (509 s) | clean | yes |
| 2419 | dfb | V3 (+ EDEN_UP_L2357_FEEDBACK_VIEWS=1 (our depth port 1370)) | T211 | standard | script end (513 s) | clean | yes |
| 2420 | dfb | K3 (control + EDEN_UP_FLASH_COUNT=1) | T211 | standard | script end (520 s) | one 1 s+ frame | yes |
| 2421 | dfb | X4 (+ both) | T211 | standard | script end (513 s) | stall at the town spot | yes |
| 2422 | dfb | K4 (control + EDEN_UP_FLASH_COUNT=1) | T211 | standard | script end (530 s) | clean | yes |
| 2423 | dfb | W4 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 (waveydude's recheck, PR 34)) | T211 | standard | script end (512 s) | clean | yes |
| 2424 | dfb | V4 (+ EDEN_UP_L2357_FEEDBACK_VIEWS=1 (our depth port 1370)) | T211 | standard | script end (532 s) | stall at the town spot | yes |
| 2425 | dfb | K5 (control + EDEN_UP_FLASH_COUNT=1) | T211 | standard | script end (514 s) | one 1 s+ frame | yes |
| 2426 | dfb | V5 (+ EDEN_UP_L2357_FEEDBACK_VIEWS=1 (our depth port 1370)) | T211 | standard | script end (508 s) | clean | yes |
| 2427 | dfb | X5 (+ both) | T211 | standard | script end (515 s) | clean | yes |
| 2428 | dfb | W5 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 (waveydude's recheck, PR 34)) | T211 | standard | script end (512 s) | clean | yes |
| 2429 | dfb | V6 (+ EDEN_UP_L2357_FEEDBACK_VIEWS=1 (our depth port 1370)) | T211 | standard | script end (513 s) | clean | yes |
| 2430 | dfb | W6 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1 (waveydude's recheck, PR 34)) | T211 | standard | script end (530 s) | clean | yes |
| 2431 | dfb | K6 (control + EDEN_UP_FLASH_COUNT=1) | T211 | standard | script end (520 s) | clean | yes |
| 2432 | dfb | X6 (+ both) | T211 | standard | script end (510 s) | stall at the town spot | yes |
| 2468 | kw | K1 (control + flash counter) | T211 | standard | script end (524 s) | clean | yes |
| 2469 | kw | W1 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1) | T211 | standard | script end (513 s) | clean; one long frame | yes |
| 2470 | kw | K2 (control + flash counter) | T211 | standard | script end (514 s) | clean; one long frame | yes |
| 2471 | kw | W2 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1) | T211 | standard | script end (531 s) | Hang watch event, went on | yes |
| 2472 | kw | K3 (control + flash counter) | T211 | standard | script end (538 s) | clean | yes |
| 2473 | kw | W3 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1) | T211 | standard | script end (508 s) | clean | yes |
| 2474 | kw | K4 (control + flash counter) | T211 | standard | script end (512 s) | clean | yes |
| 2475 | kw | W4 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1) | T211 | standard | script end (514 s) | clean | yes |
| 2476 | kw | K5 (control + flash counter) | T211 | standard | script end (520 s) | clean; one long frame | yes |
| 2477 | kw | W5 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1) | T211 | standard | script end (525 s) | clean; long GPU submission | yes |
| 2478 | kw | K6 (control + flash counter) | T211 | standard | script end (522 s) | clean | yes |
| 2479 | kw | W6 (+ EDEN_UP_DEPTH_FEEDBACK_RECHECK=1) | T211 | standard | script end (512 s) | clean; slow stretch at the town spot | yes |

## What each kit tested, and what it showed

**DFB, 24 Nov (25 starts, 0 crashes).** The rule's words, as the gate printed them before any desk read:
- V: **WIN ON FPS, WITH LOSS SIGNS** (V above K in 6 of 6 rounds; the stall leg: 3 V starts with a 1 s+ frame in the
  first 3,200 town frames against 2 K).
- W: **WIN ON FPS, WITH LOSS SIGNS** (raw flash count above K in 5 of 6 rounds; the rule's leg itself not).
- X: **WIN, A LEAD ONLY**. X reads like V.
- Town fps medians: K 13.09, V 17.16 (+31 %), W 17.80 (+36 %), X 17.62 (+35 %). W never had a 1 s+ frame at the town
  spot (V 3 of 6, X 2 of 6), but W3 and W4 had 710 to 772 ms frames there with squeeze lines. The read's lead: W, not
  V, is the depth arm to carry forward, clips first.

**KW, 25 Nov (12 starts, 0 crashes, 0 bad endings).** Does DFB's W lead hold in a second kit? **W: WIN, A LEAD ONLY**
(6 of 6 pairs): K median 13.13, W 17.835 fps; no 1 s+ frame in W in the rule's window (K2 1,020 ms at the town spot,
K5 2,825 ms on the short walk). W2 had one Hang watch event (a cache-lock wait at load +34.9 s) and went on. GPU
submissions of 400 ms or more showed only in starts with W's line (W2 414 ms, W5 460 ms). The picture legs could not
be read: an on-screen panel covered about 60 % of every recording in this kit.

## What it does not show

- The picture: DFB's capture half changed no word; KW's picture legs were covered ("could not see").
- Whether W causes the long GPU submissions or the Hang watch events (2 kits, events not a rate).
- KW ran K first in every pair, so its flash shift cannot be told from order. Neither kit changes a play setting.

## Where the verdicts come from

DFB: the kit's read of the gate's words plus its desk capture half, and a second reader's recount (AGREE-WITH-FIXES).
KW: the kit's read as summarised in our 25 Nov report-back (numbers from second-checked reads). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
