# Standing gate, 11 Nov 2026: every new switch off, standing outside the house on T120 to T130 (runs 1107 to 1224)

The standing gate is the speed check every new build had to pass on 11 Nov: the same save, the same short route (the house, the door, a scene, then standing still outside the house in the first area), docked at 1x, with every new switch off and both live arms identical. Six gates are in this group: T122, T126, the old T120 build again, T128/T129 twice, and T130; each has one warm-up start (not counted) and two counted starts, except the T120 leg, which has two counted starts only. 17 run folders (runs 1107 to 1109, 1118 to 1120, 1164 to 1165, 1185 to 1187, 1202 to 1204, 1222 to 1224); 12 counted. Each folder holds the logs as they came off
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
- **Route:** the door-wait route: a start in the house, the door, a short scene, then standing still outside the house in the first area. There is no steering, so the view cannot drift and the camera is the same in every start.
- **Kit:** one gate per build. Each gate is a warm-up start (a new build's prepared shader stores are cold, so it is not counted) and two counted starts. The T120 leg has no warm-up. Each gate is read against the other builds of the day, not only against its own starts.
- **Arms:** none. The live phases are A/A: both arms carry the same settings, so the two arms only show how much a start differs from itself. Every gate uses the same plan and settings (checked line for line up to the first T129 gate).
- **Window:** six live phases of 20 s each, the first 2 s of each not counted, so about 108 s of standing per start. The number is frames divided by seconds over the six phases.
- **Builds:** T122, T126, T120 (the old build, run again as the 'before'), T128/T129 (one binary, run twice) and T130. T126 added nine switches and T128/T129 added more; all of them were off in these starts.
- **Mode:** docked, 1x resolution, fast settings.
- **Builds in this batch:** T120, T122, T126, T128/T129, T130.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1107 | gate-t122 | W (warm-up start; both live arms identical) | T122 | docked | door-wait stand | script end (305 s) | warm-up, not counted | no: warm-up start of the gate (a new build's prepared shader stores are cold); the gate does not count it |
| 1108 | gate-t122 | C1 (control: counted start 1; both live arms identical) | T122 | docked | door-wait stand | script end (291 s) | clean, control | yes |
| 1109 | gate-t122 | C2 (control: counted start 2; both live arms identical) | T122 | docked | door-wait stand | script end (290 s) | clean, control | yes |
| 1118 | gate-t126 | W (warm-up start; both live arms identical) | T126 | docked | door-wait stand | script end (303 s) | warm-up, not counted | no: warm-up start of the gate (a new build's prepared shader stores are cold); the gate does not count it |
| 1119 | gate-t126 | C1 (control: counted start 1; both live arms identical) | T126 | docked | door-wait stand | script end (289 s) | clean, control | yes |
| 1120 | gate-t126 | C2 (control: counted start 2; both live arms identical) | T126 | docked | door-wait stand | script end (289 s) | clean, one dip phase | yes |
| 1164 | gate-t120 | C1 (control: the old T120 build run again as the 'before') | T120 | docked | door-wait stand | script end (295 s) | clean, control | yes |
| 1165 | gate-t120 | C2 (control: second T120 start) | T120 | docked | door-wait stand | script end (295 s) | clean, control | yes |
| 1185 | gate-t129 | W (warm-up start; both live arms identical) | T128/T129 | docked | door-wait stand | script end (308 s) | warm-up, not counted | no: warm-up start of the gate (a new build's prepared shader stores are cold); the gate does not count it |
| 1186 | gate-t129 | C1 (control: counted start 1; every new switch off) | T128/T129 | docked | door-wait stand | script end (297 s) | clean, control | yes |
| 1187 | gate-t129 | C2 (control: counted start 2; every new switch off) | T128/T129 | docked | door-wait stand | script end (298 s) | clean, control | yes |
| 1202 | gate-t129b | W (warm-up start; both live arms identical) | T128/T129 | docked | door-wait stand | script end (295 s) | warm-up, not counted | no: warm-up start of the gate; the gate does not count it |
| 1203 | gate-t129b | C1 (control: counted start 1; every new switch off) | T128/T129 | docked | door-wait stand | script end (297 s) | clean, control | yes |
| 1204 | gate-t129b | C2 (control: counted start 2; every new switch off) | T128/T129 | docked | door-wait stand | script end (298 s) | clean, control | yes |
| 1222 | gate-t130 | W (warm-up start; both live arms identical) | T130 | docked | door-wait stand | script end (304 s) | warm-up, not counted | no: warm-up start of the gate (a new build's prepared shader stores are cold); the gate does not count it |
| 1223 | gate-t130 | C1 (control: counted start 1; every new switch off) | T130 | docked | door-wait stand | script end (291 s) | clean, control | yes |
| 1224 | gate-t130 | C2 (control: counted start 2; every new switch off) | T130 | docked | door-wait stand | script end (291 s) | clean, control | yes |

## What each kit tested, and what it showed

**T122 gate:** warm-up 22.54 fps, counted starts 22.72 and 22.46 (mean 22.59, gap 0.27). The earlier T120 starts of the same plan gave 22.17 to 22.46 over the day (mean 22.29 over six starts), so T122 sits +0.30 above T120, which is about the size of T122's own gap between two starts. The read called it level: no loss, no gain claimed. Frames of both counted starts show the player on the same spot with the same camera.

**T126 gate:** warm-up 22.14, counted starts 22.83 and 22.06 (mean 22.44, gap 0.77; the second start had one dip phase of 21.25 fps). That is -0.14 to -0.15 against T122 and +0.16 against T120, with a start-to-start gap of up to 0.77: level. None of the suspected per-draw switch reads showed a cost here, and two starts cannot see a cost under about 0.3 fps. The second read added that two of T126's three starts were below every T120 and T122 start of the day, so the lean is slightly downward but not distinguishable from the noise. T126 built far fewer pipelines in play (9 to 13 against 62 to 64) because its pipeline list was fuller, not because of the build.

**T120 gate (the old build again):** two counted starts, 22.29 and 22.28 (gap 0.01), no warm-up. This is the 'before' that the later gates are compared with; six T120 starts across the day average 22.29 with a spread of 0.10.

**T128/T129 gate, first run:** warm-up 22.49, counted starts 22.11 and 22.08. p99 frame time 77.9 to 78.8 ms, worst frame 97 to 98 ms, no frame over 100 ms, no crash, and no switch of the new builds was on (all show 0 in the phase lines; the new log lines appear 0 times). Against T120 it is -0.20 (passes the plan's own rule of within 0.3 fps). Against T122 and T126 it is -0.50 and -0.35 on counted starts only, best guess -0.3 to -0.4 fps (about 1.5%). The second read re-derived every number and pointed out that leaving the warm-up out is not neutral: counting every start gives -0.35 against T122, -0.11 against T126 and -0.06 against T120, with zero inside every range. Fair summary: about -0.2 to -0.4 fps, an honest range of roughly +0.1 to -0.8 depending on which starts count. 'Level' is not shown and 'slower' is not proven. The noise floor across same-build starts of the day is a pooled spread of 0.20 fps, and it rests on one wide pair (T126's 0.77).

**T128/T129 gate, second run (same binary, later the same day) and T130 gate:** these two batches have no written read. The automatic run index gives T128/T129 22.09 (warm-up), 22.22 and 22.08 for the second run, and T130 22.18 (warm-up), 22.27 and 22.52. Every start ended at the script end with no crash. T130 is T129 plus the crash fixes and a change that moves one switch read off the per-method path. These numbers are mechanical: two counted starts per build do not settle a difference of a few tenths of an fps.

## What it does not show

- A speed difference smaller than about 0.3 to 0.5 fps between builds: two counted starts per build, gates hours apart, and a same-build gap of up to 0.77.
- Whether a gap between builds is the build or the time slot: no old build ran right next to a new one in these gates (a back-to-back old / new / old gate was the proposed next step).
- Anything at a heavier view, while walking, at a load or in a long session: the player only stands still here.
- Which thread sets the pace at this spot: these starts have no GPU-thread split lines.
- Any new switch working: all of them were off on purpose.

## Where the verdicts come from

For T122, T126, T120 and the first T129 gate, the kits' own reads plus a second, sceptical read of the T129 gate and of the heavy-spot gate that quotes the T120 and T126 numbers (where they differ the second read wins). The second T129 gate and the T130 gate have no read: their numbers are the runner's endings and the automatic run index only. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
