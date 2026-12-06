# Batch D warm-ups, the GPU memory test, and heap and store probes, 27 to 29 Nov 2026 (runs 2495 to 2511)

Batch D's warm-up starts on GBB's control env, the GPU memory test that followed them, and the heap and store probes of 27 to 29 Nov. 17 run folders (runs 2495 to 2511); 7 counted. Each folder holds the logs as they came off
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
- **Batch D (kits p4p, p4d) and its probes (w0g, w0r, w0f)** run GBB's control env (alpha T186, v4.0 with
  `EDEN_GUEST_SWAP_AHEAD_MIB=2048`) on his field script, **handheld, 1x**, from a test copy of the caches restored
  before each start. W0 is D's warm-up start: by the kit's design it is never a counted start; it must pass before
  any D start runs.
- **The GPU memory test (vram)** and **the store probes (t217p, t191wp, t191c)** are docked. The store probes start
  one build on a test copy of the play caches (the originals set aside) and read whether that build keeps the store
  it finds. The store probes use the crawl route cut at 300 s.
- **T186W** is T186 plus waveydude's heap reserve fix (`EDEN_UP_W_HEAP_RESERVE_FIX=1`); **T191W** is T191 plus the same.
- **Builds in this batch:** T186, T191, T217, T186W, T191W.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2495 | p4p | W0 (warm-up, GBB's control env, T186) | T186 | GBB field script | crash (59 s) | crash before the field (low GPU memory) | no: never reached gameplay (crashed 59 s in); also W0 is batch D's warm-up start: by the kit's design it is never a counted start |
| 2496 | vram | step 1: T191 with param.json category 65536 | T191 | town, long stand | crash (43 s) | crash before the field; VRAM 2.39 GiB | no: never reached gameplay (crashed 43 s in); its one measure, the Available VRAM line at boot, was read |
| 2497 | vram | step 2: T191 with param.json category 0 again | T191 | town, long stand | time limit (181 s) | ran 180 s, clean; VRAM 6.00 GiB | yes |
| 2498 | p4p | W0 (warm-up, GBB's control env, T186) | T186 | GBB field script | crash (335 s) | store reset, then crash in the area load | no: W0 is batch D's warm-up start: by the kit's design it is never a counted start; here the store was also emptied at boot (the kit's gate stopped batch D there) |
| 2499 | p4p | W0 (warm-up, GBB's control env, T186) | T186 | GBB field script | script end (497 s) | store reset; ran to the end | no: W0 is batch D's warm-up start: by the kit's design it is never a counted start; here the store was also emptied at boot (the kit's gate stopped batch D there) |
| 2500 | p4p | W0 (warm-up, GBB's control env, T186) | T186 | GBB field script | crash (404 s) | crash in the area load | no: W0 is batch D's warm-up start: by the kit's design it is never a counted start |
| 2501 | t217p | store probe: T217 on a test copy of the caches (LK's lk-k1 env) | T217 | crawl, cut at 300 s | time limit (307 s) | verdict DAMAGE: store thrown away | yes |
| 2502 | w0g | W0 with EDEN_PIPELINE_MEMORY_GATE_MS=30000 (was 2000) | T186 | GBB field script | crash (403 s) | crash in the area load | no: the change under test did not act: the app caps the gate wait at 10 s, so the kit's gate read NOT SHOWN and stopped after this start |
| 2503 | w0r | W0 without EDEN_UP_HEAP_HOLD_REFILL_MIB=96 (the refill off) | T186 | GBB field script | freeze (runner stop) (374 s) | freeze (35 s shader build), no crash | yes |
| 2504 | w0f | W0 + EDEN_UP_W_HEAP_RESERVE_FIX=1 (entry gate, try A) | T186W | GBB field script | script end (563 s) | clean; passed the crash point | yes |
| 2505 | w0f | W0 + EDEN_UP_W_HEAP_RESERVE_FIX=1 (entry gate, try B) | T186W | GBB field script | script end (550 s) | clean; passed the crash point | yes |
| 2506 | w0f | W0 + EDEN_UP_W_HEAP_RESERVE_FIX=1 (entry gate, try C) | T186W | GBB field script | script end (570 s) | clean | no: clean, but the spare served 0 growths in this start, so the entry rule could not count it |
| 2507 | t191wp | store probe: T191W on a test copy of the caches (v4.0b + EDEN_UP_W_HEAP_RESERVE_FIX=1) | T191W | crawl, cut at 300 s | time limit (304 s) | verdict DAMAGE: store thrown away | yes |
| 2508 | p4p | W0 (warm-up, GBB's control env + EDEN_UP_W_HEAP_RESERVE_FIX=1, T186W) | T186W | GBB field script | script end (578 s) | clean; passed the area load | no: W0 is batch D's warm-up start: by the kit's design it is never a counted start |
| 2509 | p4d | C01 (control 1 of 12) | T186W | GBB field script | script end (493 s) | store emptied; ran to the end | no: the store was emptied in place at boot (0 known, 1,214 left) after the restore from the warm-up's copy, so the kit's gate does not count it |
| 2510 | p4d | G1 (control without EDEN_UP_GUEST_WRITE_WAIT_MS=10000) | T186W | GBB field script | script end (527 s) | store emptied; ran to the end | no: the store was emptied in place at boot (0 known, 1,214 left), the second time in a row, so the kit's gate stopped batch D |
| 2511 | t191c | store probe: T191 on a test copy of the caches (v4.0b) | T191 | crawl, cut at 300 s | time limit (303 s) | store kept, but small (671) | yes |

## What each kit tested, and what it showed

**27 Nov: low GPU memory.** D's first W0 (2495) crashed 59 s in, before the field, with VK_ERROR_OUT_OF_DEVICE_MEMORY;
the app saw Available VRAM 2.39 GiB. The test that followed: T191 with the app's param.json category 65536 (2496)
again saw 2.39 GiB and crashed at 43 s; with category 0 (2497) it saw 6.00 GiB and ran its 180 s clean. Category 0 was
kept.

**28 Nov: W0 on T186.** In 2498 and 2499 the store was thrown away at boot: 1 of 671 records the app had written to
the copied cache (by the 2497 start on T191) translated differently under T186, so everything was prepared again.
2498 crashed after 335 s in the 120 s area load (SIGSEGV on VkPipelineBuilder, lowest free block 2 MiB); 2499 ran to
the end. 2500 started from batch D's first seed copy (store kept) and crashed at the identical address after 404 s. Two probes
followed, one change each: **w0g** (2502, `EDEN_PIPELINE_MEMORY_GATE_MS=30000`) did not act because the app caps that
wait at 10 s, and crashed the same way; **w0r** (2503, the heap-hold refill off) had no crash, but one shader build on
the GPU thread took 35.4 s with memory full and the runner ended it as a freeze (the kit's rule: TRADE).

**28 Nov: the T186W entry gate (w0f) PASSED.** 3 clean W0 starts on T186W, store kept, no crash; 2504 and 2505 reached
the heap state where 2500 crashed and got past it (counted), 2506 never reached it (clean, not counted).

**28-29 Nov: store probes on copies of the play caches.** T217 (2501) and T191W (2507) both threw the store away (1 of
671 records translated differently): verdict DAMAGE for both. T191 (2511) kept the store it found, but that store was
already small (671 pipelines) when it was copied, so the gate's floor reads DAMAGE.

**29 Nov: D on T186W.** W0 (2508) passed: store kept, no crash, area load 158.9 s. C01 (2509) and G1 (2510) both
started on a store emptied at boot (0 known, 1,214 left): the copy restored before them held the app's own records.
Two in a row is the kit's stop rule, so batch D stopped there; neither is counted.

## What it does not show

- The exact failing allocation in the W0 crashes (no symbols), and whether the reserve fix covers every form of it.
- Whether the record reset happens in play: these probes show it on test copies, on T186, T217 and T191W.
- Any D result: no counted D start ran in this window.
- Nothing here changes a play setting; the category 0 fix is to the app's install, not to play settings.

## Where the verdicts come from

The kits' own gates (each start's gate exit and its words), the W0 crash reads (all three W0 starts side by side; the
w0r freeze read), the T186W entry rule across loads, the GPU memory test's log, and our console notes of 27 to 29 Nov
written at the time of each start. One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
