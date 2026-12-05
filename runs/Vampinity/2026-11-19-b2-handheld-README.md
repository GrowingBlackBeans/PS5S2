# Handheld load-switch block, 19 Nov 2026: two load switches against controls on T191 (runs 2018 to 2026)

Nine handheld starts on T191 with play settings v4.0: three with both load switches (SD), three with the drain switch alone (DP) and three plain controls, on the standard field route with the big load. This is the handheld half of a kit whose docked half (runs 2008 to 2017) is already published. 9 run folders (runs 2018 to 2026); 9 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, resolution 1x, handheld (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`) where the kit set it, never to the owner's save.
- **Builds** are named by the binary each run booted: the boot trace's build date, and the store line's build number (= the eboot's size in bytes) where the log has one. A name like `T128/T129` means one binary that carried both kit names; `untagged (...)` is a binary no note names. Where a kit ran on a later binary than its plan named, the table shows the binary it booted.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  first control in this set (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged. Folders hold the files the run
  left: older runs have no `config.json`, and a start that never ran has only its report and result.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start (older builds print none).
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then a screenshot look and a stick push in the area past the field, ending about 300 s after the load mark.
- **Kit:** 9 handheld starts in one block on T191 (the same binary as the docked half), play settings v4.0 plus the two test lines. The docked starts of the same kit are not in this set.
- **Arms:** SD adds EDEN_NX2_TC_SUPERSEDED=1 and EDEN_UP_DRAIN_TO_POOL=1. DP adds EDEN_UP_DRAIN_TO_POOL=1 alone. C is the plain control. 3 starts each, interleaved.
- **What they do:** TC_SUPERSEDED acts on texture-cache images that a newer image has superseded (counted in the logs of every SD start); DRAIN_TO_POOL hands memory drained under pressure back to the shared pool (counted in the logs of every SD and DP start).
- **Builds in this batch:** T191.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2018 | b2-load | SD (control + EDEN_NX2_TC_SUPERSEDED=1 + EDEN_UP_DRAIN_TO_POOL=1) (start SD1) | T191 | handheld | the field route | script end (526 s) | clean, 18 s black | yes |
| 2019 | b2-load | DP (control + EDEN_UP_DRAIN_TO_POOL=1) (start DP1) | T191 | handheld | the field route | script end (505 s) | slow load, one long frame | yes |
| 2020 | b2-load | C (control: play settings v4.0 plus the two test lines) (start CB1) | T191 | handheld | the field route | script end (505 s) | clean control, 28 s black | yes |
| 2021 | b2-load | DP (control + EDEN_UP_DRAIN_TO_POOL=1) (start DP2) | T191 | handheld | the field route | script end (518 s) | clean, 18 s black | yes |
| 2022 | b2-load | C (control: play settings v4.0 plus the two test lines) (start CB2) | T191 | handheld | the field route | script end (520 s) | clean control, 32 s black | yes |
| 2023 | b2-load | SD (control + EDEN_NX2_TC_SUPERSEDED=1 + EDEN_UP_DRAIN_TO_POOL=1) (start SD2) | T191 | handheld | the field route | script end (511 s) | clean, 17 s black | yes |
| 2024 | b2-load | C (control: play settings v4.0 plus the two test lines) (start CB3) | T191 | handheld | the field route | script end (511 s) | clean control, 34 s black | yes |
| 2025 | b2-load | SD (control + EDEN_NX2_TC_SUPERSEDED=1 + EDEN_UP_DRAIN_TO_POOL=1) (start SD3) | T191 | handheld | the field route | script end (507 s) | clean, 17 s black | yes |
| 2026 | b2-load | DP (control + EDEN_UP_DRAIN_TO_POOL=1) (start DP3) | T191 | handheld | the field route | script end (518 s) | clean, 20 s black | yes |

## What each kit tested, and what it showed

**What it tested.** Whether the two load switches shorten the big load and the slow stretch after it in handheld mode, and whether they cost anything. All 9 starts ended at the script end; none crashed, lost a memory wait, logged a hang report or froze.

**Black at the big load.** SD 16.9 to 18.3 s (average 17.5), DP 18.0 to 26.8 s (average 21.7), controls 27.7 to 34.4 s (average 31.5). SD is about 44 % shorter than the controls and DP about 31 %.

**Slow stretch after the load.** Under 2 fps: SD 0 s in all three; DP 0, 0 and 9.8 s; controls 5.9, 11.0 and 15.1 s. Worst frame: SD 0.83 to 0.96 s; DP 0.80, 2.45 and 8.88 s; controls 5.39, 5.56 and 10.54 s. Back at 10 fps after the load mark: SD 20 to 22 s, DP 26 to 56 s, controls 33 to 65 s. Memory waits of a second or more were logged only in DP1 (4.25 s longest) and the three controls (2.11 to 3.76 s).

**SD against DP.** In handheld the two arms are about level: DP2 and DP3 sit next to the SD starts, and only DP1 had the long stall. So this block does not show that the extra line of SD beats DP in handheld mode (the docked half is where the two split).

**Cost.** The walk to the load was 0.2 to 0.6 new pictures a second slower in the arms than in this block's controls (screen count SD 20.05 to 20.30, DP 20.27 to 20.57, controls 20.50 to 20.68), which is 1 to 3 %. By the kit's own rule (below the controls in two of three) both arms trip it; the count over the whole field does not (SD 18.84 to 19.72, DP 18.84 to 19.40, controls 19.22 to 19.36). It stays an open point, not a finding.

**Pictures.** No new kind of fault after the load. The standing flashes in the town are a person running past the camera, and they also appear in a control.

## What it does not show

- A crash rate for either switch: three starts an arm and no crash only says none happened here.
- Anything docked: this set is handheld only; the docked half was read separately.
- That SD beats DP in handheld mode (about level here).
- That the 1 to 3 % slower walk is real or absent: it is open.
- Play behaviour: one scripted route and load, the first minutes after a boot, a screenshot look in the script.

## Where the verdicts come from

The kit's read and a second, sceptical read of it (which corrected the strength of several verdicts); the per-run numbers are from the read's table of the nine handheld starts. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
