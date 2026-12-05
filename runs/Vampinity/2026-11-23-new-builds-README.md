# Store and first starts of new builds, 23 to 25 Nov 2026: the whole-game shader set (T203s), the T212b mic ladder, plain starts of T213 to T216 (runs 2389 to 2394, 2448 to 2451)

Store work and first starts of new builds: the whole-game shader set's second pass, the T212b mic ladder at the title screen, and plain starts of T213 to T216. 10 run folders (runs 2389 to 2394, 2448 to 2451); 8 counted. Each folder holds the logs as they came off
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
- **T203s (23 Nov):** four starts on the standard route: KC1 (T191 keep check), SS1 (T206 with the whole-game shader
  set on: `EDEN_UP_SHADER_SET=1` and its prepass lines, see `arm_lines`), RC1 (T206 plain, reads the store back) and
  PC1 (T191 proof start).
- **MICQ (23 Nov, T212b):** two title-screen starts with no button press: G1 plain (the import gate) and M1 with the mic
  ladder (`EDEN_UP_MIC=1`, `_TRY=3`, `_INIT=1`, `_WHY=1`, `_LOG=2`). Nobody was at the pad. They never reach gameplay by
  design, so they are listed as not counted.
- **Day kit part 2 (25 Nov):** one plain start each of T213, T214, T215 and T216 with T211's entry env exactly
  (v4.0b + `EDEN_TEST_DISCARD_SAVE=1`, `EDEN_UP_FAULT_LOG=1`, `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1`), standard route.
- **Builds in this batch:** T191, T206, T212b, T213, T214, T215, T216.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2389 | t203s | KC1 (keep check, T191) | T191 | standard | script end (534 s) | clean; store kept | yes |
| 2390 | t203s | SS1 (set start: whole-game shader set, second pass) | T206 | standard | script end (573 s) | clean; store COMPLETE; one Hang watch event | yes |
| 2391 | t203s | RC1 (reuse check, T206) | T206 | standard | script end (519 s) | clean; store read back whole | yes |
| 2392 | t203s | PC1 (proof start, T191) | T191 | standard | script end (518 s) | clean; store kept | yes |
| 2393 | micq | G1 (plain, the import gate) | T212b | title screen | script end (134 s) | passed the import gate | no: title-screen mic test: the route waits at the title screen and ends there by design, so it never reaches gameplay |
| 2394 | micq | M1 (mic ladder: EDEN_UP_MIC=1 + _TRY=3, _INIT=1, _WHY=1, _LOG=2) | T212b | title screen | script end (260 s) | ladder ran; 1 of 14 steps gave samples | no: title-screen mic test: the route waits at the title screen and ends there by design, so it never reaches gameplay |
| 2448 | day | T213 plain start (T211's entry env, nothing new set) | T213 | standard | script end (533 s) | clean; store kept | yes |
| 2449 | day | T214 plain start (T211's entry env, nothing new set) | T214 | standard | script end (532 s) | clean; store kept | yes |
| 2450 | day | T215 plain start (T211's entry env, nothing new set) | T215 | standard | script end (526 s) | clean; store kept | yes |
| 2451 | day | T216 plain start (T211's entry env, nothing new set) | T216 | standard | script end (529 s) | clean; store kept | yes |

## What each kit tested, and what it showed

**T203s: the whole-game store is COMPLETE.** SS1's set pass found 4,995 keys left after the first pass and took all
of them in 35 s: 4,994 kept, 1 failed (a compute pipeline). The done line: 0 left, store prep_c7869791 at 78,757
records. RC1 (T206) read it back whole: 78,757 known, 0 left to prepare. The owner's T191 store prep_5093ab9e was
unchanged in size by the kit, and KC1 and PC1 reused it. SS1 had one Hang watch event later in the start and went on.
Five failed keys are in the store over the two passes.

**MICQ: the ladder ran.** G1 passed the import gate (no crash, the new imports resolved). M1 ran all 14 ladder steps:
8 gave exact zeros, 5 failed to open, and one (foreground type 1, param 2) gave real samples. During the 70 s hold the
silent state read 0x2 ("another port has the device first") every second.

**Day kit: T213 to T216 started clean, 4 of 4.** Each ran to the script end, kept the store, showed 0 Hang watch lines
and no line from a switch that should be silent. Field 18.4, 18.7, 18.6 and 19.0 fps.

## What it does not show

- Whether the 5 failed shader keys matter in play (no log shows the game asking for one).
- MICQ: one start, nobody speaking; it shows which opens deliver samples, not sound quality.
- The day kit's starts had every new switch off, so they say nothing about T213 to T216's switches; one start each.

## Where the verdicts come from

T203s: the kit's read and its second check (the answers hold). MICQ: the kit's own reader output (`read.txt`). Day
kit: the 25 Nov report-back (numbers from second-checked reads). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
