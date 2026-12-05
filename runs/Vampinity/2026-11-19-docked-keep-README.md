# Docked keep-pass and park-wait kit, 19 Nov 2026: the speed switches alone and together on T196 and T191 (runs 1957 to 2007, 12 starts)

Docked starts on the standard field route with the big load: six starts with both speed halves together on T196 (three cycles of two starts) and six single starts of batch A, each with one half alone (park wait on T191, keep-pass on T196). This set holds only part of each kit: the sibling starts, including the batch A controls (runs 1997 to 2017), are published separately. 12 run folders (runs 1957 to 1962, 1996, 1998, 2000, 2003, 2005, 2007); 12 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, resolution 1x, docked (each folder's `declared.json` says which).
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
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then a screenshot look 120 s after the load mark, a stick push, and the end about 300 s after the load mark.
- **Pair cycles (runs 1957 to 1962):** three cycles, each a fresh install of T196 followed by two starts with park wait and keep-pass together, docked. The question was whether the first start after an install crashes and the second does not.
- **Batch A (runs 1996 to 2007):** twelve docked starts in the full kit, one per cycle, each the first start after a fresh install, alternating T191 and T196. Park wait alone ran on T191 (a01, a08, a10), keep-pass alone on T196 (a03, a05, a12). Each arm is the batch's control (play settings v4.0 plus the two test lines) plus its one line: EDEN_UP_L1639_PARK_WAIT=1 or EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1. This set holds the six arm starts; the six controls are published separately.
- **Docked mode in every start.** Same script, same shader store.
- **Builds in this batch:** T191, T196.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1957 | pair-cycles | both halves together (park wait + keep-pass), first or second start of the cycle (cycle 1, start A, first after the install) | T196 | docked | the field route | script end (531 s) | clean | yes |
| 1958 | pair-cycles | both halves together (park wait + keep-pass), first or second start of the cycle (cycle 1, start B) | T196 | docked | the field route | script end (528 s) | clean | yes |
| 1959 | pair-cycles | both halves together (park wait + keep-pass), first or second start of the cycle (cycle 2, start A, first after the install) | T196 | docked | the field route | script end (519 s) | clean | yes |
| 1960 | pair-cycles | both halves together (park wait + keep-pass), first or second start of the cycle (cycle 2, start B) | T196 | docked | the field route | script end (521 s) | clean | yes |
| 1961 | pair-cycles | both halves together (park wait + keep-pass), first or second start of the cycle (cycle 3, start A, first after the install) | T196 | docked | the field route | script end (512 s) | near-freeze after the load | yes |
| 1962 | pair-cycles | both halves together (park wait + keep-pass), first or second start of the cycle (cycle 3, start B) | T196 | docked | the field route | crash (342 s) | crash, test-side buffer | yes |
| 1996 | park-wait | park wait alone (control + EDEN_UP_L1639_PARK_WAIT=1) (batch A start a01) | T191 | docked | the field route | crash (298 s) | crash, game side | yes |
| 1998 | keep-pass | keep-pass alone (control + EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1) (batch A start a03) | T196 | docked | the field route | script end (506 s) | near-freeze after the load | yes |
| 2000 | keep-pass | keep-pass alone (control + EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1) (batch A start a05) | T196 | docked | the field route | crash (340 s) | crash, test-side buffer | yes |
| 2003 | park-wait | park wait alone (control + EDEN_UP_L1639_PARK_WAIT=1) (batch A start a08) | T191 | docked | the field route | script end (502 s) | clean, faster field walk | yes |
| 2005 | park-wait | park wait alone (control + EDEN_UP_L1639_PARK_WAIT=1) (batch A start a10) | T191 | docked | the field route | script end (504 s) | near-freeze after the load | yes |
| 2007 | keep-pass | keep-pass alone (control + EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1) (batch A start a12) | T196 | docked | the field route | script end (510 s) | clean, faster field walk | yes |

## What each kit tested, and what it showed

**What it tested.** Whether the two speed halves, alone or together, make docked play faster, and whether they change how the docked load ends. Docked at this load is a hard case: the graphics memory pool runs dry after the big load.

**Speed.** Each half gains about 3 to 4 new pictures a second on the field walk: park wait 23.3 to 23.5 against 19.7 to 20.1 in the T191 controls, keep-pass 22.7 to 23.0 against 19.7 to 20.1 in the T196 controls (3 starts against 3, no overlap on either build; screen count and the game's counter agree). After the load the gain rests on one start each (park wait 14.8 fps in the last minute against 11.2 and 12.9; keep-pass 17.75 against 13.2 and 13.2).

**How the starts ended.** In batch A park wait alone had 1 game-side crash, 1 near-freeze and 1 clean start; keep-pass alone had 1 test-side crash, 1 near-freeze and 1 clean start. Their controls crashed 1 of 3 each, so the crash counts cannot tell the arms from the controls. The near-freezes (a start that ends but never gets back to 10 fps) appeared only in arm starts (3 of 12 finished starts against 0 of 10 controls), but all three were also first starts after a fresh install, and one (run2005) overlapped a build on the test computer, so the switch cannot be told apart from the install. The read's call was to hold park wait alone out of the play settings.

**The pair cycles.** Of the six pair starts here, four ended clean, one was a near-freeze (run1961) and one crashed inside the screenshot look (run1962). No first start after an install crashed (0 of 3); the one crash was a second start. Over all 11 pair starts on T196 the read counts 4 bad: 2 game-side crashes, 1 test-side crash and 1 near-freeze.

**Docked itself.** Across all docked controls with play settings v4.0 the read counted 2 game-side crashes in 13 (about 1 in 7, 95 % range 4 to 42 %). Both happened in first starts after an install and the rate for an ordinary start is not known, so docked is not shown to be safe at this load.

## What it does not show

- A crash rate for any arm: three starts an arm leave the true rate anywhere from about 6 to 79 %.
- Whether the near-freezes come from the switches or from being the first start after an install: every start in batch A was a first start.
- The controls of batch A and the other starts of the pair kit: they are in the sibling sets.
- Play behaviour: scripted route, the first minutes after a boot, a screenshot look in the script (it caused the test-side crashes).
- Anything handheld.

## Where the verdicts come from

The batch A read and a second, sceptical read of it (which tightened the verdict wording and added the install and busy-computer caveats). The read of the pair cycles did not survive on its own, so those six starts rest on the pooled counts in the batch A read, the runner's endings and the automatic index. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
