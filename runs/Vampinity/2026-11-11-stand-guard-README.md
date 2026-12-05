# Pipeline preload and copy-guard price kits, 11 Nov 2026: standing and door starts on T126 and T120 (runs 1143 to 1159)

Three standing kits, docked at 1x on a base PS5: a pipeline preload kit on T126 (the door route, four starts: control, preload everything, preload plus the mesh cache, control) and two kits that priced the copy guard on T120, one at the heavy view (four starts) and one standing outside the house (seven starts). 15 run folders (runs 1143 to 1146, 1149 to 1159); 14 counted. Each folder holds the logs as they came off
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
- **Route:** two routes. The door route (kits pipes-preload and guard-cost): a start in the house, the door, a short scene, a greeting, then standing still outside the house in the first area for six 20 s live phases. The steered heavy-view route (kit heavy-guard): 13 steering points to the heavy view in the first area, then standing still for six 20 s phases.
- **Kit pipes-preload (T126):** C1 control, P1 preload all pipelines at boot, M1 preload plus the mesh cache, C2 control. All four had the pipeline-list keep and shader prep on.
- **Kit heavy-guard (T120):** order tracker, guard, guard, tracker; the arms differ only by the copy guard at level 3. The copy guard makes the emulated CPU wait for or copy memory pages the GPU is still reading, so a frame drawn one step ahead does not pick up half-written data.
- **Kit guard-cost (T120):** order warm-up (guard), control, guard, guard, control, control, guard; same two arms, same view in all seven starts.
- **Mode:** docked, 1x. The two guard kits ran fast settings (one frame ahead) with the usage tracker on in both arms.
- **Window:** the live phases are A/A (nothing flipped); the number is frames divided by seconds over six 20 s phases with the first 2 s of each not counted (about 108 s of standing). For pipes-preload the plan also counts the pipelines built while playing and the memory lines.
- **Builds in this batch:** T120, T126.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1143 | pipes-preload | C1 (control, first boot on this pipeline list) | T126 | docked | door-wait stand | script end (306 s) | clean, control | yes |
| 1144 | pipes-preload | P1 (preload all pipelines at boot) | T126 | docked | door-wait stand | script end (300 s) | clean, memory burst | yes |
| 1145 | pipes-preload | M1 (preload all pipelines plus the mesh cache) | T126 | docked | door-wait stand | script end (299 s) | clean, preload + mesh | yes |
| 1146 | pipes-preload | C2 (control; boot reference) | T126 | docked | door-wait stand | script end (297 s) | clean, control | yes |
| 1149 | heavy-guard | T1 (no guard, first start of the batch) | T120 | docked | heavy-view stand | script end (272 s) | clean, no guard | yes |
| 1150 | heavy-guard | G1 (copy guard on) | T120 | docked | heavy-view stand | script end (255 s) | clean, guard | yes |
| 1151 | heavy-guard | G2 (copy guard on) | T120 | docked | heavy-view stand | script end (258 s) | clean, guard | yes |
| 1152 | heavy-guard | T2 (no guard, last start of the batch) | T120 | docked | heavy-view stand | script end (256 s) | clean, no guard | yes |
| 1153 | guard-cost | W (warm-up start with the copy guard on) | T120 | docked | door-wait stand | script end (308 s) | warm-up, not counted | no: warm-up start of the kit; the plan does not count it |
| 1154 | guard-cost | C1 (control: no guard) | T120 | docked | door-wait stand | script end (294 s) | clean, control | yes |
| 1155 | guard-cost | G1 (copy guard on) | T120 | docked | door-wait stand | script end (293 s) | clean, guard | yes |
| 1156 | guard-cost | G2 (copy guard on) | T120 | docked | door-wait stand | script end (291 s) | clean, guard | yes |
| 1157 | guard-cost | C2 (control: no guard) | T120 | docked | door-wait stand | script end (291 s) | clean, control | yes |
| 1158 | guard-cost | C3 (control: no guard) | T120 | docked | door-wait stand | script end (292 s) | clean, control | yes |
| 1159 | guard-cost | G3 (copy guard on) | T120 | docked | door-wait stand | script end (292 s) | clean, guard | yes |

## What each kit tested, and what it showed

**pipes-preload (T126):** preload-all removed every pipeline build while playing on this route: the controls built 99 and 100 (368 and 309 ms on the GPU thread), P1 and M1 logged no build over 2 ms. The hitches that go away are small, though: the two biggest builds are two mesh pipelines of 61 to 70 ms when the door opens, and the worst frames of every start are not pipeline builds: the biggest (630 to 783 ms) fall at the load into the house in all four, preload or not, and the card's worst (340 to 520 ms) at the start of the next scene. The second read checked the same stretch at 5 s resolution and found no frame gain at the door (controls 184 and 203 ms, preload 251 and 156 ms), so a saving is not shown. The cost is a longer boot (+5.6 to +8.0 s against the second control's 17.9 s), host heap +96 to +128 MiB for P1 (+32 to +64 for M1, at the edge of the control spread of 32 MiB) and 8 MiB more GPU shader memory. P1, which ran the preload alone, ran graphics memory dry once at the scene start: 25 driver out-of-memory requests (23 'still no memory'), one refused image, 2 MiB available and an extra 520 ms frame; M1 had one request, served, and the controls none, so one run each cannot say whether that is the preload or chance. The mesh cache on top added nothing seen: preload-all already builds those records. The first control was the first boot on this list, so its own boot included a one-off shader preparation and is not a fair boot reference. Verdict: not a default; offer it as an option only after it passes the exit route with no out-of-memory line, three runs next to controls. Standing fps was level (22.09, 22.10, 22.37, 22.35).

**heavy-guard (T120):** at the heavy view the guard cost 0 to 0.7 fps: no guard 17.36 and 16.71 (mean 17.03), guard 16.63 and 16.69 (mean 16.66), a raw gap of 0.37 fps (2.2%). The batch cannot pin it, because the steered walk stopped at slightly different views: the first no-guard start faced a little to the left with a lighter scene and reached the spot 12 s later, the second no-guard start drew about 9% more per frame and still ran at the guard starts' speed. The second read lined the two no-guard starts up by draws per frame and read about 0.5 fps (3%) at the guard starts' load, the same percent as the standing price below; it is a hint from two points. p99 and the worst frame were not worse with the guard (p99 medians 68.3 and 69.7 ms without, 70.6 and 68.2 with). The small dark flashes seen standing went away with the guard (2 of 2 no-guard starts had one, 0 of 2 guard starts), but the one-frame all-white flash did not (1 of 2 without, 2 of 2 with), so the guard does not stop that kind.

**guard-cost (T120):** standing outside the house the guard cost about 0.7 fps (3%): no guard 24.33, 24.17, 24.71 (mean 24.40), guard 23.69, 23.52, 23.82 (mean 23.68), warm-up 23.41 not counted. The honest range is 0.35 to 1.19 fps, every guard start was slower than every control start, the gap is larger than either arm's own spread (0.30 and 0.54), and the second read showed the same price with a different window and that run order cannot explain it. p99 and worst frames were no worse (p99 medians 76.3, 75.6 and 75.8 ms without, 75.4, 74.6 and 73.2 with). The dark flash meter saw one start without the guard (1 of 3) and none with it (0 of 3); no all-white flash appeared in either arm. Phases alternate slow and fast by 0.5 to 1 fps in every start, both arms, locked to the A/B order; averaging all six phases cancels it. Advice: do not make the guard a default of the fast settings yet; ship it as an opt-in line, because these starts stood still and could not see door loads, scene cuts or camera swings, which is where the guard is known to cause trouble and where its copying cost is probably largest.

## What it does not show

- Anything while moving: no door load, scene cut or camera swing was tested for the guard, and the preload kit only stands after one door walk.
- A clean heavy-view price for the guard: the four starts stood at slightly different views, only two starts per arm.
- Whether the out-of-memory burst in the preload start is the preload or chance: one start each.
- A frame gain from preloading: none was shown at 5 s resolution; the saved build time is about 300 to 370 ms per start.
- Bright one-frame flashes: the dark-dip meter does not see them, and the all-white counts come from the video check and a few frames looked at by eye.
- A speed difference between the two spots: 3.0% against 2.2% (about 3% with the second read's view correction) lie inside each other's ranges.

## Where the verdicts come from

The kits' own reads and a second, sceptical read for each (the preload kit and the guard price notes); where they differ the second read wins. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
