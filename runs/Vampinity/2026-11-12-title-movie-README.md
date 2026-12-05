# Title-movie kit, 12 Nov 2026: more AV1 decoder threads on T132/T134 (runs 1265 to 1270)

Six hands-free title starts on T132/T134, docked, with no button pressed, each playing the 99 s title movie to its end. The question: is the AV1 decoder short of CPU, which makes the movie drop about a third of its frames after the cut to the second shot while the game still presents 60 fps? Three arms (control, 8 threads, 8 threads with a frame delay of 4), each run twice. 6 run folders (runs 1265 to 1270); 6 counted. Each folder holds the logs as they came off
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
- **Route:** the title is left alone with no button at all (a press would pick Continue and stop the movie); the script ends about 105 s after the title menu, after the movie's end-of-stream line.
- **Arms:** A = control (dav1d with 4 threads, frame delay auto); B = A + EDEN_NX2_AV1_THREADS=8; D = A + EDEN_NX2_AV1_THREADS=8 + EDEN_NX2_AV1_FRAME_DELAY=4. Order A1 B1 D1 A2 B2 D2.
- **Store:** both switches are in the shader-store stamp, so the first start of each arm ran on a cold store and the second on a warm one; the kit's read shows the cold or warm store does not explain the difference.
- **Scoring:** frames dropped late over the whole movie and in the heavy stretch after the cut, plus a frame-difference check on the right edge of the recording.
- **Builds in this batch:** T132/T134.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1265 | title-av1 | A control (4 decoder threads, frame delay auto), first start of its settings (cold shader store) | T132/T134 | docked | title movie | script end (200 s) | 709 frames dropped | yes |
| 1266 | title-av1 | B (control + EDEN_NX2_AV1_THREADS=8), cold shader store | T132/T134 | docked | title movie | script end (195 s) | 172 dropped | yes |
| 1267 | title-av1 | D (control + EDEN_NX2_AV1_THREADS=8 + EDEN_NX2_AV1_FRAME_DELAY=4), cold shader store | T132/T134 | docked | title movie | script end (194 s) | 87 dropped | yes |
| 1268 | title-av1 | A control (4 decoder threads, frame delay auto), warm shader store | T132/T134 | docked | title movie | script end (175 s) | 652 dropped | yes |
| 1269 | title-av1 | B (control + EDEN_NX2_AV1_THREADS=8), warm shader store | T132/T134 | docked | title movie | script end (175 s) | 132 dropped | yes |
| 1270 | title-av1 | D (control + EDEN_NX2_AV1_THREADS=8 + EDEN_NX2_AV1_FRAME_DELAY=4), warm shader store | T132/T134 | docked | title movie | script end (175 s) | 74 dropped | yes |

## What each kit tested, and what it showed

**title-av1, 12 Nov: do more decoder threads fix the title-movie stutter?** Yes for D, mostly for B. Frames thrown away over the whole movie: control 709 and 652, B 172 and 132, D 87 and 74. In the heavy stretch after the cut the controls dropped 44 to 45% of the frames (about 33 pictures a second shown), B 3.8% and D 1.6 to 1.8%. The 0.15 to 0.33 s freezes on the recording appeared only in the controls. Every B and D start beat every control, cold or warm. Costs: about 18 to 20 MiB more heap in use with B and 37 MiB with D while the movie plays (about 32 MiB stays held), a few single 42 to 49 ms frames during the movie, no change in frame rate on the title, start-up time or picture clock; the 92 to 98 ms hitch when the logo appears did not change. One point is open: the flash meter counts more small dark flickers in B and D (35.7 and 41.0 a minute against 27.1 for the controls), all in the stretch right after the cut; most likely it only sees the movie playing smoothly, but a side-by-side clip was still owed.

## What it does not show

- The opening movie after New Game: no button was pressed, so it never played.
- Play outside the movies: the extra threads exist only while a decoder is open, so any effect in memory-heavy places is untested.
- Why 4 threads fall short: no per-frame decoder timing line existed in this build, so a CPU shortage is the inference, not a measurement.
- A fresh install, the Continue path (a press cuts the movie short) or long sessions.
- Sound sync itself: no log measures the sound, only the picture clock.

## Where the verdicts come from

The kit's read and a second read, which recounted every total and corrected the heavy-stretch percentages and the store notes. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
