# T198 kit, 19 Nov 2026: entry, mic check and first arms on T198 (runs 2063 to 2078)

The T198 build tested handheld on play settings v4.0 with the short stand route: two entry tries, the game's microphone feature in a tone and load-check mode, and four test switches (P1, S1, R0, R1) in the first arms part. 16 starts, 19 Nov. 16 run folders (runs 2063 to 2078); 15 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, handheld (each folder's `declared.json` says which).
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
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then it stands and ends 200 s after the load (the short stand route).
- **Kit:** T198, handheld on play settings v4.0 (no v4.0b switch set). Entry: 2 tries of 3 control starts. Mic: tone start, control, tone start. Arms part 1: 7 starts here.
- **Arms:** MT = tone and load check only, nothing opened. P1 = a play report call fix. S1 = skip empty submits. R0 = read-skip check only. R1 = read skip with the check set (nothing is skipped).
- **Counting:** each arm has one start in this set, so none is a verdict. CB0 is not counted by design.
- **Builds in this batch:** T198.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2063 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (409 s) | clean, 1 Hang watch event | yes |
| 2064 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (405 s) | clean | yes |
| 2065 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (425 s) | clean, one Hang watch event | yes |
| 2066 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (417 s) | clean | yes |
| 2067 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (408 s) | clean | yes |
| 2068 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (422 s) | clean | yes |
| 2069 | t198 | MT (mic tone + load check: EDEN_UP_MIC=1, EDEN_UP_MIC_TEST_TONE=1, EDEN_UP_MIC_LOAD_CHECK=1; nothing is opened) | T198 | handheld | short stand | script end (428 s) | clean, slowest recovery | yes |
| 2070 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (423 s) | clean | yes |
| 2071 | t198 | MT (mic tone + load check: EDEN_UP_MIC=1, EDEN_UP_MIC_TEST_TONE=1, EDEN_UP_MIC_LOAD_CHECK=1; nothing is opened) | T198 | handheld | short stand | script end (415 s) | clean, library not reached | yes |
| 2072 | t198 | CB0 (control, not counted by design) | T198 | handheld | short stand | script end (416 s) | control, not counted | no: not counted by the list's own design (the first start of the part) |
| 2073 | t198 | P1 (play report fix: EDEN_UP_E909_PREPO_10500=1) | T198 | handheld | short stand | script end (412 s) | switch took, quit differs | yes |
| 2074 | t198 | S1 (EDEN_UP_EXACT_EMPTY_SUBMITS=1) | T198 | handheld | short stand | script end (410 s) | switch took, fast load | yes |
| 2075 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (417 s) | clean | yes |
| 2076 | t198 | R0 (read-skip check only: EDEN_UP_L1479_READ_SKIP_CHECK=1) | T198 | handheld | short stand | script end (411 s) | check took, buffer half empty | yes |
| 2077 | t198 | R1 (read skip + check: EDEN_UP_L1479_READ_SKIP=1) | T198 | handheld | short stand | script end (414 s) | switch took, nothing compared | yes |
| 2078 | t198 | CB (handheld control, nothing new set) | T198 | handheld | short stand | script end (407 s) | clean | yes |

## What each kit tested, and what it showed

**Entry (6 controls plus the mic part's control).** All 7 ended at the script end with no crash and no lost memory wait. Field speed 18.0 to 18.7 fps. Back to 12 fps 51 to 78 s after the load, 2783 to 3149 frames in the 200 s after it. One Hang watch event (entry try 1, CB3) at 26 s after the load, inside the stall every start has. The first entry check shut on it, which the second read called wrong: it was one event, not a hang. These are handheld starts, so they do not compare with docked T200 numbers; against the 18 Nov handheld entry starts they are the same.

**Microphone feature (MT1, MT2).** Both tone starts logged the same library line: the load call did not refuse, but 0 of 3 function names were found, and no way of 6 worked. Nothing was opened and no start fed anything. Both ran clean after that line. The next step is a small diagnostic build that logs why the lookup finds nothing.

**Arms part 1.** All four switches took. No crash, lost wait or Hang watch event with P1, S1, R0 or R1 in their one start each. P1a had a different quit (one start). S1a was fastest back from the load (41 s) and P1a slowest of the arms (81 s), but MT1 (a start with idle test code) was slower still (89 s), so these differences are inside the spread of the 10 controls (51 to 78 s). R0 and R1 compared 0 reads in their buffer half, so R1's clean result covers the texture half only.

## What it does not show

- A verdict on any arm: one start each, and the list's own rule needs more.
- Flashes or late frames: the clips were not read.
- Docked mode, v4.0b, or play past about 200 s after the load.
- That the buffer half of the read-skip switch is clean.
- Whether the microphone feature can be reached at all.
- One more arms1 start (S1b) is not in this set: the run was cut when the disk filled.

## Where the verdicts come from

The kit plan, a first desk read of the entry, mic and arms starts, and a second, sceptical read of the kit's starts. The second read wins where they differ. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
