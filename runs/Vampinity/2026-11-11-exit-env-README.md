# Exit and settings kits, 11 Nov 2026: pipeline memory gate, a tester's settings, driver memory settings and Faster CPU emulation on T120 to T129 (runs 1113 to 1221)

Six small kits, all docked at 1x on a base PS5: five on the steered exit route from the first area into the next area (the area change and the big load) with a memory census on (a pipeline memory gate and a clean-up burst on T122, an outside tester's settings on T120 and on T126 with a heap rescue arm, three driver memory settings on T122) and one Faster CPU emulation kit on T128/T129 that ran both on the standing route outside the house and on the exit route. One run per arm throughout. 24 run folders (runs 1113 to 1117, 1160 to 1163, 1176 to 1177, 1180 to 1184, 1214 to 1221); 24 counted. Each folder holds the logs as they came off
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
- **Route:** the steered exit route: a walk through the first area (steered by the minimap), a talk scene, a dark stretch, the area change and a few seconds of black (the big load), then about 35 s in the next area where a scene plays. The route stops before the field. The standing starts of the Faster CPU kit use the door-wait route: the house, the door, a short scene, then standing still outside the house.
- **Kit exit-gate (T122, runs 1113 to 1117):** control, pipeline memory gate at 128 MiB free, the same gate at 256 MiB, area clean-up burst 300 (instead of 100), control.
- **Kit tester-env (T120, runs 1160 to 1163):** our default settings; an outside tester's settings (from a crash report on another console), which hold the guest reserve floor at 512 and lower the image budgets; the everyday settings file as shipped; the tester's settings plus the heap wait and skip-stale-uploads lines the everyday file lacks. Our settings differ from the everyday file in about 20 lines, so the default start is not a clean pair with the others.
- **Kit tester-rescue (T126, runs 1176 and 1177):** the tester's settings, then the same plus the heap rescue (when the heap is about to refuse a small request it tries every thread's arena first).
- **Kit exit-vma (T122, runs 1180 to 1184):** control, driver memory blocks of 8 MiB, driver memory trim, kept heap arenas switched off, control.
- **Kit fastcpu (T128/T129, runs 1214 to 1221):** Faster CPU emulation (the menu setting that makes the translator inexact) off and on while standing outside the house (five starts), and on, off, on on the exit route (three starts).
- **Read:** the memory census every 2 s (its 'low' is the smallest largest free block since the previous line), driver memory lines, heap failure lines, fps over the walk, the talk, the area change and the next area; frames checked by eye in every start.
- **Builds in this batch:** T120, T122, T126, T128/T129.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1113 | exit-gate | C1 (control: no gate, burst 100) | T122 | docked | exit route | script end (215 s) | crossed, control | yes |
| 1114 | exit-gate | G1 (pipeline memory gate at 128 MiB free) | T122 | docked | exit route | script end (215 s) | crossed, gate never acted | yes |
| 1115 | exit-gate | H1 (pipeline memory gate at 256 MiB free) | T122 | docked | exit route | script end (214 s) | crossed, gate never acted | yes |
| 1116 | exit-gate | B1 (area clean-up burst 300 instead of 100) | T122 | docked | exit route | script end (229 s) | crossed, clean-up smaller | yes |
| 1117 | exit-gate | C2 (control: no gate, burst 100) | T122 | docked | exit route | script end (216 s) | crossed, control | yes |
| 1160 | tester-env | D1 (our default settings as shipped for T120) | T120 | docked | exit route | script end (233 s) | crossed, lowest 66 MiB | yes |
| 1161 | tester-env | H1 (the outside tester's settings, plus our census and pipeline-list lines) | T120 | docked | exit route | script end (227 s) | crossed, free block hit 0 | yes |
| 1162 | tester-env | E1 (the everyday settings file as shipped) | T120 | docked | exit route | script end (231 s) | crossed, one skipped save | yes |
| 1163 | tester-env | H2 (the tester's settings plus the heap wait and skip-stale-uploads lines) | T120 | docked | exit route | script end (219 s) | crossed, free block hit 1 | yes |
| 1176 | tester-rescue | H1 on T126 (the tester's settings, control for the rescue arm) | T126 | docked | exit route | script end (232 s) | crossed, control | yes |
| 1177 | tester-rescue | H3 on T126 (the tester's settings plus the heap rescue) | T126 | docked | exit route | script end (219 s) | crossed, rescue never ran | yes |
| 1180 | exit-vma | C1 (control, first start of the batch) | T122 | docked | exit route | script end (235 s) | crossed, control | yes |
| 1181 | exit-vma | V1 (driver memory blocks of 8 MiB) | T122 | docked | exit route | script end (231 s) | crossed, slack cut | yes |
| 1182 | exit-vma | T1 (driver memory trim) | T122 | docked | exit route | script end (222 s) | crossed, some churn | yes |
| 1183 | exit-vma | K1 (kept heap arenas switched off) | T122 | docked | exit route | script end (223 s) | crossed, heap unchanged | yes |
| 1184 | exit-vma | C2 (control, last start of the batch) | T122 | docked | exit route | script end (223 s) | crossed, control | yes |
| 1214 | fastcpu-stand | C1 (control: Faster CPU emulation off) | T128/T129 | docked | door-wait stand | script end (290 s) | clean, control | yes |
| 1215 | fastcpu-stand | U1 (Faster CPU emulation on) | T128/T129 | docked | door-wait stand | script end (291 s) | clean, on | yes |
| 1216 | fastcpu-stand | C2 (control: Faster CPU emulation off) | T128/T129 | docked | door-wait stand | script end (290 s) | clean, control | yes |
| 1217 | fastcpu-stand | U2 (Faster CPU emulation on) | T128/T129 | docked | door-wait stand | script end (288 s) | clean, on | yes |
| 1218 | fastcpu-stand | G1 (planned: on plus the copy guard; the guard was not in its settings, so a third 'on' start) | T128/T129 | docked | door-wait stand | script end (287 s) | clean, on (no guard) | yes |
| 1219 | fastcpu-exit | U1 (Faster CPU emulation on) | T128/T129 | docked | exit route | script end (216 s) | crossed, on | yes |
| 1220 | fastcpu-exit | C1 (control: Faster CPU emulation off) | T128/T129 | docked | exit route | script end (217 s) | crossed, control | yes |
| 1221 | fastcpu-exit | U2 (Faster CPU emulation on) | T128/T129 | docked | exit route | script end (216 s) | crossed, on | yes |

## What each kit tested, and what it showed

**exit-gate (T122):** all five starts crossed to the next area and ended by the script, no crash. Memory gets close to empty just before the black: three of the five logged a moment with no single free 16 MiB range (the control run1113 in the first area, the gate-128 start and the burst-300 start just before the black). The free block at the black was 821, 360, 298, 502 and 263 MiB, and the two controls differ by hundreds of MiB at one 10 s sample, so that is the noise. The pipeline memory gate, armed at 128 and 256, never made a build wait (no 'builds waited' line; only 9 and 10 pipelines were built in those starts), so it cannot have raised the lowest free block. Burst 300 cut the clean-up at the area change to 20 MiB (37 images) against 100 to 108 MiB in the controls, deleted 1,241 MiB over the whole run against 2,149 to 2,401, and left a free block of 467 MiB 20 s later against 691 to 825: one run, but in the wrong direction. fps was the same everywhere: the walk 20.4 to 21.4, the talk 31.5 to 33.0, the first 20 s after the black 36.4 to 38.3. One control had a single junk frame (a dark band over the picture). The verdict: none of the three arms is worth offering.

**tester-env (T120):** none of the four arms crashed and all reached the next area. With the tester's settings, the everyday file and the tester's settings plus the heap wait the largest free block fell to 0 to 6 MiB twice (mid-walk in the first area and at the area change) and recovered (9, 3 and 6 moments at 20 MiB or less); our default never went below 66 MiB. The tester's three edits saved nothing here: the reserve floor of 512 sits above the 256 MiB reserve, so about 190 MiB is never lent to graphics when memory is short, and the lower image budgets about doubled the images deleted and re-made (23,027 against 10,763). The everyday file had one refused 37.8 MiB request (the 20 s driver pipeline cache save, skipped harmlessly). The tester's own crash was in a heavier place (about 1 GiB more game memory at the world, a big load about 76 s in, a much larger heap); our route does not reproduce it. Walk fps 20.0 to 22.2 in every arm; after the area change 36.5 to 38.4 in the three tester and everyday arms against 30.3 for our default.

**tester-rescue (T126):** both starts reached the next area and neither crashed, but the rescue never ran: no request of 4 MiB or less was refused, so it was asked about nothing. Free memory did drop to 1 to 16 MiB in both, at the same spots as on T120. The only heap refusal was the same 37.8 MiB cache save (the rescue only covers 4 MiB or less). This pair says nothing about whether the rescue helps; it only shows the switch costs nothing when it does not run. The first start also did all of the shader preparation at boot, so the pair is not order-fair.

**exit-vma (T122):** all five reached the next area and stood about 35 s in it; no crash, no refusal, no driver out-of-memory line. Area-change lows (MiB): control 57, blocks of 8 MiB 34, trim 32, no kept arenas 38, control 96; the two controls differ by more than any candidate does. Blocks of 8 MiB and the trim each cut the driver's unused block memory by 120 to 250 MiB (slack median 287 and 303 against 404 to 484), but the freed memory stays in pieces and the largest free block did not grow. The trim also showed churn, 15 over-budget images at the first load and five 'out of device memory' warnings. Kept arenas off changed nothing in the heap; its 12 MiB whole-play low came in the first area, at the same seconds as dips in the other runs, so the route is the likely cause, though harm is not ruled out. Calls: blocks of 8 MiB worth one repeat (3 against 3), trim parked, kept arenas off retired as a memory lever. The number to track from here on is the census 'low' minimum over the whole play, counted as runs under 64 MiB.

**fastcpu (T128/T129):** standing outside the house, off gave 24.13 and 24.38 fps (mean 24.26) and on gave 24.06, 23.78 and 24.02 (mean 23.95); the gap is -0.30, about the size of the 0.25 to 0.28 spread inside one setting. On the exit route on gave 28.8 and 28.7 against 28.8 off. No crash, no device lost, no VK_ERROR line in the five on starts, flashes unchanged, p99 and worst frames the same. The third 'on' standing start was meant to carry the copy guard but the guard was not in its settings, so whether the guard still holds the picture with Faster CPU on is not answered. The on starts built more pipelines on the exit route (21 and 24 against 10) but other T129 exit controls that day built 13 to 31. Verdict: neutral; leave it off in our fast settings. A tester's 33 fps standing figure does not come from this setting (the second read ranks handheld mode as the most likely cause).

## What it does not show

- Whether any arm helps or hurts: one start per arm, and the two controls of a kit differ by more than most arms.
- The field: the exit route stops before it, so the first-area walk, the area change and the next area are all it sees.
- A cold shader cache or a heavier starting place like the tester's: the console's caches were not touched.
- A device loss late in a session: these starts end after 216 to 291 s.
- Whether the heap rescue works under real load: it never ran in these starts.
- The copy guard together with Faster CPU: the planned guard start had no guard in its settings.
- Anything under the control spread: 40 MiB at the area change, a few hundred MiB in the after-median, about 1 fps in speed.

## Where the verdicts come from

The kits' own reads, and for the exit-vma, tester-env, tester-rescue and fastcpu kits also a second, sceptical read that rechecked the numbers (where they differ the second read wins). The exit-gate kit has its first read only. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
