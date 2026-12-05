# Before-play shader pass, drain at the big load and memory at the load, 13 Nov 2026: T162, T166 and T173, handheld (runs 1382 to 1410)

Five linked kits of 13 Nov, all handheld 1x. First the before-play shader pass (T162, then T173), then a crash route from the field into the big load with a pressure drain off and on (queued on T162, mostly run on T166), then five memory arms at that load on T173. The pass tests use the house-door route; the load tests use the route from the field to the area past the field. 29 run folders (runs 1382 to 1410); 19 counted. Each folder holds the logs as they came off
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
- **Route:** the pass tests load a test save in the house, go out of the house door and take a short walk outside; the script clock starts after the pass, and the cold version waits long at the title. The load tests load a field save, steer to the gate, go through the big load, take 120 s with no input, then a short look, a short walk in the area past the field, and stand until about 300 s after the load. A load start counts only if it reaches the load; surviving means the script finishes with no crash file.
- **Kit:** preload-t162 (8 starts), drain-repro (8 starts, 4 on T162 and 4 on T166), drain-ab (5 starts on T166), t173-preload (3 starts), mem-at-load (5 starts on T173). Handheld 1x on warm stores with a test save that the game cannot overwrite.
- **Arms:** pass tests on T162: a pass held to 300 s; a pass with no limit and a second start that should skip it; the driver's disk cache with a larger size cap (240 s), with the cache off (240 s), and as one database (240 s, then a full pass and a second start). T173: pass held to 300 s, full pass, second start. Drain tests: C control (drain counted only), D drain on (frees deleted buffers held at the load). Memory arms on T173: C control, D drain, S stale-texture cleaner after the area change plus a slack-map count, H idle heap arenas adopted wide, E all of these plus the conservative graphics-memory mode.
- **Route versions:** the first two route versions missed the gate (4 starts), the third reached the load in 1 of 3, the fourth (frozen) in its first start; those starts are not counted. A route that stood against an obstacle before the gate counts as a miss.
- **Fairness:** one start per arm for the pass tests; the drain A/B alternates C and D but ran 2 against 3 and the two survivors began the load about 15 s later than every start that died, so timing and arm are tangled.
- **Builds in this batch:** T162, T166, T173.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1382 | preload-t162 | a (first start of T162, pass held to 300 s) | T162 | handheld | house-door cold | script end (1213 s) | clean, pass held to 300 s | yes |
| 1383 | preload-t162 | b (pass with no limit) | T162 | handheld | house-door cold | script end (950 s) | clean | yes |
| 1384 | preload-t162 | b second start (should skip the pass) | T162 | handheld | house-door warm | script stopped (343 s) | never reached the game | no: never reached the game: an early wait timed out |
| 1385 | preload-t162 | d (driver cache with a larger size cap, pass 240 s) | T162 | handheld | house-door cold | script end (851 s) | clean, pass still slowed | yes |
| 1386 | preload-t162 | f (driver disk cache off, pass 240 s) | T162 | handheld | house-door cold | script end (441 s) | clean, pass held speed | yes |
| 1387 | preload-t162 | g (driver cache as a database, pass 240 s) | T162 | handheld | house-door cold | time limit (569 s) | never reached the game | no: never reached the game: the wait for gameplay was never met |
| 1388 | preload-t162 | h full (database, no limit) | T162 | handheld | house-door cold | script stopped (975 s) | never reached the game | no: never reached the game: an early wait timed out |
| 1389 | preload-t162 | h second start (should skip the pass) | T162 | handheld | house-door warm | script stopped (351 s) | never reached the game | no: never reached the game: an early wait timed out |
| 1390 | drain-repro | C1 (control, drain counted only) | T162 | handheld | field route | script stopped (259 s) | route missed the gate | no: the route missed the gate, so the big load was not reached |
| 1391 | drain-repro | D1 (drain on) | T162 | handheld | field route | script stopped (246 s) | route missed the gate | no: the route missed the gate, so the big load was not reached |
| 1392 | drain-repro | C2 (control, drain counted only) | T162 | handheld | field route | script stopped (247 s) | route missed the gate | no: the route missed the gate, so the big load was not reached |
| 1393 | drain-repro | D2 (drain on) | T162 | handheld | field route | script stopped (262 s) | route stuck at the gate | no: the route missed the gate, so the big load was not reached |
| 1394 | drain-repro | C1 (control, drain counted only) | T166 | handheld | field route | script stopped (264 s) | route stood against an obstacle | no: the route stood against an obstacle before the gate, so the big load was not reached |
| 1395 | drain-repro | D1 (drain on) | T166 | handheld | field route | crash (207 s) | crash in the load | yes |
| 1396 | drain-repro | C2 (control, drain counted only) | T166 | handheld | field route | script stopped (243 s) | route stood against an obstacle | no: the route stood against an obstacle before the gate, so the big load was not reached |
| 1397 | drain-repro | D2 (drain on) | T166 | handheld | field route | script end (524 s) | through the load | yes |
| 1398 | drain-ab | C1 (control, drain off) | T166 | handheld | frozen field route | crash (216 s) | crash in the load (SIGSEGV) | yes |
| 1399 | drain-ab | D1 (drain on) | T166 | handheld | frozen field route | crash (219 s) | crash in the load (SIGSEGV) | yes |
| 1400 | drain-ab | C2 (control, drain off) | T166 | handheld | frozen field route | crash (219 s) | crash in the load (SIGSEGV) | yes |
| 1401 | drain-ab | D2 (drain on) | T166 | handheld | frozen field route | script end (515 s) | through the load | yes |
| 1402 | drain-ab | D3 (drain on) | T166 | handheld | frozen field route | crash (218 s) | crash in the load (SIGSEGV) | yes |
| 1403 | t173-preload | speed (pass held to 300 s, T172's cache fixes) | T173 | handheld | house-door cold | script end (793 s) | clean, 55 to 60 keys a second | yes |
| 1404 | t173-preload | full pass, no time limit | T173 | handheld | house-door cold | crash (2007 s) | crash in the game part, pass done | yes |
| 1405 | t173-preload | second start (pass should be skipped) | T173 | handheld | house-door warm | script end (198 s) | clean, pass skipped in 0 s | yes |
| 1406 | mem-at-load | C (control, no new switch) | T173 | handheld | field route | crash (220 s) | crash in the load (bad_alloc) | yes |
| 1407 | mem-at-load | D (drain on) | T173 | handheld | field route | crash (210 s) | crash in the load (bad_alloc) | yes |
| 1408 | mem-at-load | S (stale-texture cleaner after the area change, slack-map count) | T173 | handheld | field route | crash (241 s) | crash in the load (bad_alloc) | yes |
| 1409 | mem-at-load | H (idle heap arenas adopted wide) | T173 | handheld | field route | crash (233 s) | crash in the load (SIGSEGV) | yes |
| 1410 | mem-at-load | E (all levers together, conservative graphics-memory mode) | T173 | handheld | field route | crash (200 s) | crash in the load (bad_alloc) | yes |

## What each kit tested, and what it showed

**Before-play pass on T162 (runs 1382 to 1389).** The pass prepares every shader of a whole-game list before the title. With the driver's disk cache on, the kit's summary is that it ran at about 30 keys a second and fell to about 5 after 90 to 200 s in every run (default size or a larger cap). With the cache off it held 27.5 a second (run 1386). The driver's small writes choked the console disk: after a pass the app's own cache write took 95 to 103 s instead of 6.5 s. Four starts after those passes (1384, 1387, 1388, 1389) never reached the game, two of them second starts that should have skipped the pass in seconds; the later finding was that the disk stays slow for some minutes after a pass, which fits but is not shown for these four. After the group about 19,000 of about 73,000 keys were in the kept store. The database-mode arm never reached the game, so it was not shown usable.

**Before-play pass on T173 (runs 1403 to 1405).** With T172's driver cache fixes the 300 s pass held 55 to 60 keys a second for 250 s (47 MiB written; before, it collapsed to about 5). The full pass took 29,167 keys in 1,505 s, fast for 250 s and then about 12 a second, and ended with 29,166 of 29,167 keys kept (store 78,722 records, 747 MiB). Its own game part then crashed on a guest page about 380 s after the guest start, so a play session in the same process as a full pass is not safe; restart after the pass. The second start skipped the pass in 0.0 s, ran at a median of 31.4 fps and did not crash.

**Drain at the big load (runs 1390 to 1402).** The load from the field into the area past the field had ended both hand sessions. The first seven starts mostly tested the route: runs 1390 to 1394 and 1396 never reached the load and are not counted. Run 1395 (drain on) freed 1,268 MiB once and died 7 s into the load with a failed memory request on the graphics thread. Run 1397 (drain on) was the first through: the load began at 173 s, the drains freed about 1,536 MiB in four passes, and it stood 300 s in the area. On the frozen route (runs 1398 to 1402) drain off survived 0 of 2 and drain on 1 of 3 (run 1401: about 24 s black, then about 297 s in the area at 14 to 16 fps). Counting every start of this group that reached the load, drain on got through 2 of 7 and drain off 0 of 3 (the controls). The mechanism read the same in both arms: the pool was full, and a thread read a 2 MiB piece of game memory that had been packed away and waited up to 10 s for a free block; with the drain on that thread was the graphics thread, which holds the cache locks and is the only one that can free graphics memory, so nothing freed. The drain did not cause it.

**Memory at the load on T173 (runs 1406 to 1410).** Five arms, one start each, all died at the load: four with a failed 3.7 to 9.9 MiB heap request on the graphics thread and one (heap arm) with a memory-copy fault. None of the levers tested alone or together got a start through.

## What it does not show

- That the drain works or does not: 2 of 7 against 0 of 3 is a handful of starts, and both survivors arrived at the load later than the starts that died.
- That any memory arm helps: one start each, all dead.
- Why four starts after a pass never reached the game; only the later disk finding is a lead.
- A play-speed comparison: frame rates on the load routes mix the field and the dead starts' short runs.
- That the whole-game shader set is used in play: that was still open after the second T173 start.

## Where the verdicts come from

The kits' own read summaries (a reader and a checker per kit, kept as short dated entries), the route notes, the runner's endings and the crash census. The full per-kit read notes for these starts were not kept, so per-run numbers are only those the summaries name. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
