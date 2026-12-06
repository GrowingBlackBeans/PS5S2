# Reach-counter kit, 20 Nov 2026: which code places run on the standard route, docked and handheld, on T202, plus one T203 store start (runs 2166 to 2177, without 2168 and 2176)

A counting build (T202) that records which of 29 code places run on the standard field-to-past-field route, with docked controls, two docked and two handheld counter starts, all on play settings v4.0b plus the kit's two test lines, 20 Nov. One T203 start that was meant to build a full pipeline store is included. Two runs of the batch (2168, 2176) are not in this PR. 10 run folders (runs 2166 to 2167, 2169 to 2175, 2177); 10 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, docked and handheld (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start.
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then a standing wait, a short look, a short walk into the town and a stand (about 300 s after the load; scripts end at 510 to 522 s of app time).
- **Kit:** T202 (10 starts in 4 lists: entry DC1 DC2 DC3, entry2 DC4 DC5 DC6, reach-d RD1 RD2 docked, reach-h RH1 RH2 handheld) and T203 (1 store build start, SB1, docked). Runs 2168 (DC3) and 2176 are not in this PR. Play settings v4.0b plus the kit's two test lines.
- **Arms:** DC is the plain docked control. RD and RH add one line, EDEN_UP_REACH_COUNT=1, which prints how often each of 29 code places runs (docked for RD, handheld for RH). SB1 is the control plus EDEN_UP_COMPUTE_WAIT_LOG=1 on T203, meant to build a whole-game pipeline store.
- **Fairness:** the counter batches have no control of their own and there is no handheld control, so every cost comparison is across batches and a hint at most. The six docked controls ran first.
- **Builds in this batch:** T202, T203.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2166 | t202 | DC (plain docked control, play settings v4.0b + the kit's two test lines) | T202 | docked | standard | script end (521 s) | clean, control | yes |
| 2167 | t202 | DC (plain docked control, play settings v4.0b + the kit's two test lines) | T202 | docked | standard | script end (516 s) | clean, control | yes |
| 2169 | t202 | DC (plain docked control, play settings v4.0b + the kit's two test lines) | T202 | docked | standard | script end (519 s) | clean, Hang watch in the load | yes |
| 2170 | t202 | DC (plain docked control, play settings v4.0b + the kit's two test lines) | T202 | docked | standard | script end (516 s) | clean, 2 white frames in the town | yes |
| 2171 | t202 | DC (plain docked control, play settings v4.0b + the kit's two test lines) | T202 | docked | standard | script end (517 s) | clean, control | yes |
| 2172 | t202 | RD1 (docked control + EDEN_UP_REACH_COUNT=1, the reach counter) | T202 | docked | standard | script end (515 s) | clean, counter on | yes |
| 2173 | t202 | RD2 (docked control + EDEN_UP_REACH_COUNT=1, the reach counter) | T202 | docked | standard | script end (522 s) | clean, broken frame in the town | yes |
| 2174 | t202 | RH1 (handheld control + EDEN_UP_REACH_COUNT=1, the reach counter) | T202 | handheld | standard | script end (510 s) | clean, counter on, handheld | yes |
| 2175 | t202 | RH2 (handheld control + EDEN_UP_REACH_COUNT=1, the reach counter) | T202 | handheld | standard | script end (517 s) | clean, counter on, handheld | yes |
| 2177 | t203 | SB1 (T203 store build start: docked control + EDEN_UP_COMPUTE_WAIT_LOG=1; meant to build a whole-game pipeline store) | T203 | docked | standard | script end (521 s) | clean, but no store build | yes |

## What each kit tested, and what it showed

**Reach counter (T202).** In all four counter starts 18 of the 29 places ran (the frame sentinel and 17 switch sites), docked and handheld. A fifth, dma_ahead, ran only 2, 0, 1 and 2 times in RD1, RD2, RH1, RH2, so its switch cannot show a speed effect on this route. 10 places read 0 in all four starts: for some by design (dma_trust counts only with its read-ahead switch, which no start set), for some because of the setup (the warm store of 78,735 pipelines, so nothing waits on an unbuilt pipeline) and six because the event never happened on this route. A count above 0 says the code ran, never that its switch helps. The counter's stop line is missing in all four starts: the last count line comes 35 to 46 s before the script's end, so a place reached only in that last stretch is not seen. Five of the reached places can count where their switch could not act, so their yes is an upper bound.

**Controls.** Five docked controls here finished at the script end (a sixth, DC3, crashed and is not in this PR): back to 12 fps in 65 to 86 s, field 18.6 to 19.6 fps, load black 28.5 to 34.6 s. DC4 wrote one Hang watch report in its load stall (the GPU back held the texture cache lock, the GPU was idle and caught up) and went on.

**Cost of the counter.** A lead only. RD1 and RD2 were back to 12 fps after 90 and 83 s against 65 to 86 s in the controls, and the card read longer stalls (47 and 56 s against 20 to 39 s), but RD2's 83 s sits inside the control range, frames in the first 90 s after the load are inside it for both, RD2's low frame count is all its town slowdown, and a coarser stall measure does not confirm the longer stalls. The counter batches also ran after every control. The handheld starts were back after 30 and 35 s with the field at 19.8 and 19.6 fps and no stall flagged, but there is no handheld control.

**The town moment.** Two starts show a broken picture in the town about 166 to 168 s after the load, at the end of the short walk into the town: DC5 (two white frames with magenta and cyan smears, a 1749 ms frame, 6.1 fps in that window) and RD2 (a frame with black blocks and cyan patches, a 2316 ms frame, 1.6 fps, a 2 s frozen picture, then about 80 s at 7 to 8 fps). DC1 had a 1071 ms frame there with no broken picture. That is a broken picture in 2 of the 9 starts that got there, not tied to the counter.

**T203 store start (run2177).** It was meant to build a whole-game pipeline store (about 2 h of preparation) and did not. The start ran its script to the end (521 s) and the game booted, built this console's own 4,204 recorded pipelines and kept 3,779 of them, with 0 left to prepare, so the app moved on before any preparation pass. The whole-game pass runs only with two switches (EDEN_UP_SHADER_SET and its prepass switch) that this start did not set, so nothing failed: the expectation did not match the env. The new store is a small boot-list store, not the whole-game one. On the standard route it was back to 12 fps in 73 s with the field at 18.7 fps (one start, no verdict). The gate printed 0 for four counted code places; those cover the boot list only and are not verdicts.

## What it does not show

- A cost or a gain from the counter or from any switch: reach says only that code ran.
- A handheld cost: there is no handheld control.
- Anything on a cold store, another route, the field at another time of day or a later area: one route, a warm store.
- That the town picture break is tied to the counter, or how often it happens (2 of the 9 starts that got there).
- Anything about the whole-game pipeline store: run2177 built only the boot-list store.
- The last 35 to 46 s of each counter start (the stop line is missing).

## Where the verdicts come from

The kit's own read of these starts and a second, sceptical read that recounted every start from the raw logs; for run2177 a desk read of the app log and the build source and a second check of it. The second read wins where they differ: the counter cost is a hint and the town break is 2 of 9 starts. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
