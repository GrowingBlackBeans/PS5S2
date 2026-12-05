# Keep-pass + park wait away from the field walk, 18 Nov 2026: a house-door route and docked field starts on T196 (runs 1910 to 1928)

19 starts on T196 testing keep-pass + park wait (KS) outside its usual handheld field walk: seven handheld starts on a house-door route with a long stand outside the house, then twelve docked starts of the field route (a three-start pair and a nine-start batch). 19 run folders (runs 1910 to 1928); 17 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, resolution 1x, docked and handheld (each folder's `declared.json` says which).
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
- **Route (handheld, runs 1910 to 1916):** the house-door route: continue a save copy made before the door, leave the house, a short walk, then a longer stand (about two minutes) outside the house. About 6 min a start.
- **Route (docked, runs 1917 to 1928):** the standard field route (the field walk, the big load, then a stand in the area past the field), console in docked mode at 1x. About 8.5 min a start.
- **Build:** T196 in all 19 starts, one shader store reused.
- **Arms:** controls with 171 settings lines; KS = control + EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 + EDEN_UP_L1639_PARK_WAIT=1.
- **Order:** house route CB0 (warm-up) CB1 KS1 KS2 CB2 CB3 KS3; first docked kit DCB0 (warm-up) DKS1 DCB1; second docked kit DCB1 DKS1 DCB2 DKS2 DCB3 DKS3 DCB4 DKS4 DCB5.
- **Question:** does the gain seen on the handheld field walk also appear elsewhere, and does the pair crash docked?
- **Builds in this batch:** T196.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1910 | house-stand | CB0 (control, warm-up) | T196 | handheld | house-door route | script end (340 s) | warm-up, not counted | no: Warm-up start: the pipelines the boot list still holds are the field's, so the kit does not count it. |
| 1911 | house-stand | CB1 (control) | T196 | handheld | house-door route | script end (358 s) | control | yes |
| 1912 | house-stand | KS1 (keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | handheld | house-door route | script end (335 s) | counter up, clean | yes |
| 1913 | house-stand | KS2 (keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | handheld | house-door route | script end (339 s) | counter up, clean | yes |
| 1914 | house-stand | CB2 (control) | T196 | handheld | house-door route | script end (335 s) | control | yes |
| 1915 | house-stand | CB3 (control) | T196 | handheld | house-door route | script end (340 s) | control | yes |
| 1916 | house-stand | KS3 (keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | handheld | house-door route | script end (335 s) | counter up, clean | yes |
| 1917 | docked-first-pair | DCB0 (docked control, warm-up) | T196 | docked | field route | script end (521 s) | warm-up, not counted | no: Warm-up start: the first docked start on this build, after handheld starts; the kit does not count it. |
| 1918 | docked-first-pair | DKS1 (docked keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | docked | field route | crash (259 s) | crash in the load | yes |
| 1919 | docked-first-pair | DCB1 (docked control) | T196 | docked | field route | script end (513 s) | control, clean | yes |
| 1920 | docked-nine | DCB1 (docked control) | T196 | docked | field route | script end (526 s) | control, clean | yes |
| 1921 | docked-nine | DKS1 (docked keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | docked | field route | crash (257 s) | crash in the load | yes |
| 1922 | docked-nine | DCB2 (docked control) | T196 | docked | field route | crash (334 s) | crash, out of memory | yes |
| 1923 | docked-nine | DKS2 (docked keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | docked | field route | script end (526 s) | clean, counter up | yes |
| 1924 | docked-nine | DCB3 (docked control) | T196 | docked | field route | script end (513 s) | control, clean | yes |
| 1925 | docked-nine | DKS3 (docked keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | docked | field route | script end (528 s) | clean, counter up | yes |
| 1926 | docked-nine | DCB4 (docked control) | T196 | docked | field route | script end (512 s) | control, clean | yes |
| 1927 | docked-nine | DKS4 (docked keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1) | T196 | docked | field route | script end (524 s) | clean, counter up | yes |
| 1928 | docked-nine | DCB5 (docked control) | T196 | docked | field route | script end (542 s) | control, clean | yes |

## What each kit tested, and what it showed

**House-door route, handheld (7 starts).** All seven ran to script end, none crashed. At the stand the game's counter read 32.9 to 33.7 fps with KS against 23.4 to 24.9 for the controls (three starts each). The view there is a close, nearly static view outside the house, so new pictures on the screen could not be counted.

**Docked field route (12 starts).** Where it ran, docked KS was up on screen in the field, 27.4 to 28.0 new pictures a second against 19.8 to 20.9 for controls, and higher after the load on the last-minute counter (20.6 to 21.1 against 11.1 to 13.6). Over the whole stretch after the load the docked fps was much lower and the gap smaller: a later memory read measured mean fps 3.9 to 6.8 for six clean controls and 3.3, 7.3 and 16.1 for the three clean KS starts of the nine-start batch, so the last-minute figures overstate it.

Crashes in these 12 docked starts: KS 2 of 5 (DKS1 of each batch, both inside the big load, an invalid memory access with the memory pool at 0 MiB free and a lost fault wait) and controls 1 of 7 (DCB2, a different crash: graphics memory ran out on a screenshot-sized buffer during the test script's own screen look). Both KS crashes were the first KS start of their batch, but the later KS starts of the nine-start batch (DKS2 to DKS4) ran clean, so a first-start effect is not supported. Same build, same settings lines and same route as the clean starts: nothing in the settings separates them. Which half of the pair is to blame, or docked mode itself, is not decided.

## What it does not show

- Whether KS is safe docked: 2 crashes in 5 KS starts against 1 in 7 controls cannot separate the two, and neither half has run docked alone.
- Pictures on the house-door route: the stand is a static close view.
- The town or any later area: no route here gets past the house door.
- Docked fps over the whole stretch after the load beyond the memory read's mean figures.

## Where the verdicts come from

The kits' own batch tables and their day read (field and last-minute figures), a second check of the docked crashes, the crash-class read and the docked memory read; the runner's endings fill the rest. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
