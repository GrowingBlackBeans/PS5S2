# First-start rounds, 12 and 13 Nov 2026: New Game on empty and filled caches, T130 to T160 (runs 1233 to 1381)

A base PS5 starting the game the way a new player does: caches emptied (a first start), New Game, the whole opening watched, the house, the door and a stand outside. Most kits ran a cold start followed by one or two warm starts on the caches it left, docked, on T130, T132/T134, T137 and three untagged 13 Nov builds; the last two runs are a handheld Continue route on T160. 75 run folders (runs 1233 to 1242, 1271 to 1276, 1288 to 1296, 1301 to 1312, 1317 to 1328, 1334 to 1339, 1342 to 1348, 1354 to 1358, 1365, 1367 to 1371, 1380 to 1381); 70 counted. Each folder holds the logs as they came off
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
- **Route:** a New Game route (the opening watched in full, no skipping, the house, then out of the door and a stand outside). The two door kits (door-d1, door-d3) use a short route that Continues from a house save and goes straight out of the door; the last two runs Continue from a house save in handheld mode.
- **Kit t130-default and t130-pair (T130):** default settings against the switch pair EDEN_GBB_TRUST_COPY=1 plus EDEN_NX2_RESNAPSHOT=0, and the owner's fast settings file.
- **Kit t134-v6, t134-v7, t134-v8-v9, t134-v10-v11 (T132/T134 binary):** the pair as the base, then eight fix switches, then builder and memory settings, then the memory wait and rescue, then the shader-memory freeing lines. Each group is a cold start followed by two warm ones.
- **Kit untagged-v12, t137-v13-v14, door-d1, door-d3, v16-v17:** measuring lines at the door surges, a 15 s memory wait, and the driver copy-propagation fix (EDEN_NX2_RADV_COPY_PROP_FREE=1).
- **Kit boot-fs and t160-start:** three groups of memory switches against a control on a first-start route, and two starts on T160.
- **Store and caches:** a cold start has the pipeline, driver and code caches absent (checked before each group); starts after it reuse what the first one wrote. No run kept the pipeline list frozen, so each start saved its list like a player's.
- **Builds in this batch:** T130, T132/T134, T137, T160, untagged (12 Nov build), untagged (13 Nov build a), untagged (13 Nov build b), untagged (13 Nov build c).

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1233 | t130-default | D cold (default settings, empty caches) | T130 | docked | opening watch | crash (246 s) | crash at the first 3D scene | yes |
| 1234 | t130-default | D warm (default settings, caches from the first start) | T130 | docked | opening watch | crash (510 s) | crash at the house door | yes |
| 1235 | t130-default | D cold (default settings, empty caches) | T130 | docked | opening watch | script stopped (784 s) | froze at the first 3D scene | yes |
| 1236 | t130-default | D warm (default settings, caches from the first start) | T130 | docked | opening watch | crash (498 s) | crash at the house door | yes |
| 1237 | t130-default | D cold (default settings, empty caches, repeat) | T130 | docked | opening watch | script stopped (788 s) | froze at the first 3D scene | yes |
| 1238 | t130-default | D warm (default settings, caches from the first start) | T130 | docked | opening watch | crash (514 s) | crash at the house door | yes |
| 1239 | t130-pair | P2 cold (default + EDEN_GBB_TRUST_COPY=1 + EDEN_NX2_RESNAPSHOT=0, empty caches) | T130 | docked | opening watch | crash (521 s) | past the stall, crash in the house | yes |
| 1240 | t130-pair | P2 warm (default + EDEN_GBB_TRUST_COPY=1 + EDEN_NX2_RESNAPSHOT=0, caches from the first start) | T130 | docked | opening watch | crash (455 s) | crash at the house door | yes |
| 1241 | t130-pair | P3 cold (the owner's fast settings file, which contains the pair and EDEN_NX2_FRAMES_AHEAD=1; empty caches) | T130 | docked | opening watch | crash (543 s) | crash after the opening | yes |
| 1242 | t130-pair | P3 warm (the owner's fast settings file, caches from the first start) | T130 | docked | opening watch | crash (456 s) | crash in the file service | yes |
| 1271 | t134-v6 | G1 cold (pair EDEN_GBB_TRUST_COPY=1 + EDEN_NX2_RESNAPSHOT=0 + EDEN_UP_MEM_CENSUS=1, empty caches) | T132/T134 | docked | opening and door | crash (513 s) | crash in the house | yes |
| 1272 | t134-v6 | G1 warm (same settings, caches from start 1) | T132/T134 | docked | opening and door | crash (455 s) | crash at the house door | yes |
| 1273 | t134-v6 | G1 warm (same settings, caches from starts 1 and 2) | T132/T134 | docked | opening and door | script end (523 s) | clean, reached outside | yes |
| 1274 | t134-v6 | G2 cold (G1 + eight fix switches: EDEN_UP_HLE_REPLY_BUFFER=1, EDEN_UP_HLE_OOM_RETRY=1, EDEN_UP_DECODE_KEPT_LEVELS=2, EDEN_UP_GUEST_WRITE_WAIT_MS=10000, EDEN_UP_HEAP_STEAL=3, EDEN_UP_JIT_LEND_UNDER_FLOOR=2, EDEN_UP_DRAW_ENUM_GUARD=2, EDEN_UP_FRAME_WAIT_PROGRESS=30; empty caches) | T132/T134 | docked | opening and door | crash (524 s) | crash in the house | yes |
| 1275 | t134-v6 | G2 warm (fixes on, caches from start 1) | T132/T134 | docked | opening and door | crash (457 s) | crash at the house door | yes |
| 1276 | t134-v6 | G2 warm (fixes on, caches from starts 1 and 2) | T132/T134 | docked | opening and door | crash (485 s) | crash (abort) after freezing outside | yes |
| 1288 | t134-v7 | g1 cold (G1 + EDEN_NX2_PIPELINE_WORKERS=2 + EDEN_PIPELINE_MEMORY_GATE_MIB=256 + EDEN_PIPELINE_MEMORY_GATE_WORKERS=1: two builders and a memory gate; empty caches) | T132/T134 | docked | opening and door | crash (542 s) | crash at the door | yes |
| 1289 | t134-v7 | g1 warm (two builders + gate, caches from start 1) | T132/T134 | docked | opening and door | script end (532 s) | clean | yes |
| 1290 | t134-v7 | g1 warm (two builders + gate, caches from starts 1 and 2) | T132/T134 | docked | opening and door | script end (532 s) | clean | yes |
| 1291 | t134-v7 | g2 cold (g1 + EDEN_STREAM_RING_MIB=64 + EDEN_VMA_BLOCK_MIB=8, keep-arenas line removed; empty caches) | T132/T134 | docked | opening and door | script end (629 s) | clean (near miss) | yes |
| 1292 | t134-v7 | g2 warm (g2 settings, caches from start 1) | T132/T134 | docked | opening and door | script end (533 s) | clean | yes |
| 1293 | t134-v7 | g2 warm (g2 settings, caches from starts 1 and 2) | T132/T134 | docked | opening and door | script end (528 s) | clean | yes |
| 1294 | t134-v7 | g3 cold (v6 G1 + EDEN_STREAM_RING_MIB=64 + EDEN_VMA_BLOCK_MIB=8, keep-arenas line removed, eight builders; empty caches) | T132/T134 | docked | opening and door | crash (517 s) | crash at the door | yes |
| 1295 | t134-v7 | g3 warm (g3 settings, caches from start 1) | T132/T134 | docked | opening and door | script end (525 s) | clean | yes |
| 1296 | t134-v7 | g3 warm (g3 settings, caches from starts 1 and 2) | T132/T134 | docked | opening and door | script end (527 s) | clean | yes |
| 1301 | t134-v8-v9 | r1 (v7 g2 settings: two builders, memory gate, ring 64, VMA 8), cold | T132/T134 | docked | opening and door | crash (545 s) | crash at the door | yes |
| 1302 | t134-v8-v9 | r1 (v7 g2 settings: two builders, memory gate, ring 64, VMA 8), warm | T132/T134 | docked | opening and door | script end (531 s) | clean | yes |
| 1303 | t134-v8-v9 | r1 (v7 g2 settings: two builders, memory gate, ring 64, VMA 8), warm | T132/T134 | docked | opening and door | script end (529 s) | clean | yes |
| 1304 | t134-v8-v9 | r2 (r1 + EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), cold | T132/T134 | docked | opening and door | script end (605 s) | clean (near miss) | yes |
| 1305 | t134-v8-v9 | r2 (r1 + EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), warm | T132/T134 | docked | opening and door | script end (531 s) | clean | yes |
| 1306 | t134-v8-v9 | r2 (r1 + EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), warm | T132/T134 | docked | opening and door | script end (528 s) | clean | yes |
| 1307 | t134-v8-v9 | r1 of the confirmation round (r2 settings: EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), cold | T132/T134 | docked | opening and door | crash (583 s) | crash at the door | yes |
| 1308 | t134-v8-v9 | r1 of the confirmation round (r2 settings), warm | T132/T134 | docked | opening and door | script end (532 s) | clean | yes |
| 1309 | t134-v8-v9 | r1 of the confirmation round (r2 settings), warm | T132/T134 | docked | opening and door | script end (529 s) | clean | yes |
| 1310 | t134-v8-v9 | r2 of the confirmation round (r2 settings: EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_HEAP_RESCUE=1), cold | T132/T134 | docked | opening and door | crash (554 s) | crash at the door | yes |
| 1311 | t134-v8-v9 | r2 of the confirmation round (r2 settings), warm | T132/T134 | docked | opening and door | script end (535 s) | clean | yes |
| 1312 | t134-v8-v9 | r2 of the confirmation round (r2 settings), warm | T132/T134 | docked | opening and door | script end (533 s) | clean | yes |
| 1317 | t134-v10-v11 | r1 (r2 settings + EDEN_UP_IR_FREE=1 + EDEN_UP_IR_FREE_RUNTIME=1), cold | T132/T134 | docked | opening and door | script end (632 s) | clean (near miss) | yes |
| 1318 | t134-v10-v11 | r1 (r2 settings + EDEN_UP_IR_FREE=1 + EDEN_UP_IR_FREE_RUNTIME=1), warm | T132/T134 | docked | opening and door | script end (530 s) | clean | yes |
| 1319 | t134-v10-v11 | r1 (r2 settings + EDEN_UP_IR_FREE=1 + EDEN_UP_IR_FREE_RUNTIME=1), warm | T132/T134 | docked | opening and door | script end (528 s) | clean | yes |
| 1320 | t134-v10-v11 | r2 (r1 + EDEN_NX2_PIPELINE_WORKERS=1: one builder), cold | T132/T134 | docked | opening and door | script end (641 s) | clean (near miss) | yes |
| 1321 | t134-v10-v11 | r2 (r1 + EDEN_NX2_PIPELINE_WORKERS=1: one builder), warm | T132/T134 | docked | opening and door | script end (538 s) | clean | yes |
| 1322 | t134-v10-v11 | r2 (r1 + EDEN_NX2_PIPELINE_WORKERS=1: one builder), warm | T132/T134 | docked | opening and door | script end (536 s) | clean | yes |
| 1323 | t134-v10-v11 | r1 of the confirmation round (r1 settings: EDEN_UP_IR_FREE=1 + EDEN_UP_IR_FREE_RUNTIME=1, two builders), cold | T132/T134 | docked | opening and door | crash (557 s) | crash on arrival | yes |
| 1324 | t134-v10-v11 | r1 of the confirmation round (r1 settings), warm | T132/T134 | docked | opening and door | script end (528 s) | clean | yes |
| 1325 | t134-v10-v11 | r1 of the confirmation round (r1 settings), warm | T132/T134 | docked | opening and door | script end (530 s) | clean | yes |
| 1326 | t134-v10-v11 | r2 of the confirmation round (r1 settings), cold | T132/T134 | docked | opening and door | crash (535 s) | crash at the door | yes |
| 1327 | t134-v10-v11 | r2 of the confirmation round (r1 settings), warm | T132/T134 | docked | opening and door | script end (534 s) | clean | yes |
| 1328 | t134-v10-v11 | r2 of the confirmation round (r1 settings), warm | T132/T134 | docked | opening and door | script end (530 s) | clean | yes |
| 1334 | untagged-v12 | r1 cold (r1 settings + EDEN_UP_BUILD_BURST_LOG=1, a log-only measuring line; empty caches) | untagged (12 Nov build) | docked | opening and door | script end (604 s) | clean (measure lost) | yes |
| 1335 | untagged-v12 | r1 warm (same settings) | untagged (12 Nov build) | docked | opening and door | script end (525 s) | clean | yes |
| 1336 | untagged-v12 | r1 warm (same settings) | untagged (12 Nov build) | docked | opening and door | script end (531 s) | clean | yes |
| 1337 | untagged-v12 | s1 cold control of the wave test (r1 settings + EDEN_UP_BUILD_BURST_LOG=1 + EDEN_UP_DRIVER_BUILD_LOG=1 + EDEN_UP_IR_FREE_LOG=1, all log-only; empty caches) | untagged (12 Nov build) | docked | opening and door | script end (606 s) | clean | yes |
| 1338 | untagged-v12 | s2 'driver only' (warm caches + EDEN_UP_PIPELINE_COLD=1 + RADV_DEBUG=nocache) | untagged (12 Nov build) | docked | opening and door | script stopped (315 s) | never reached the door | no: never reached the house or the door; the kit's own read calls it invalid for the test and says to rerun it |
| 1339 | untagged-v12 | s3 'translation only' (warm caches + EDEN_UP_PIPELINE_COLD=1 + EDEN_UP_SHADER_PREP=0) | untagged (12 Nov build) | docked | opening and door | script end (524 s) | clean, no wave | yes |
| 1342 | t137-v13-v14 | cold (EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_BIG_STACKS=1 + EDEN_UP_BUILD_BURST_LOG=1, measuring lines only) | T137 | docked | opening and door | crash (547 s) | crash after the door | yes |
| 1343 | t137-v13-v14 | warm (same settings) | T137 | docked | opening and door | script end (538 s) | clean | yes |
| 1344 | t137-v13-v14 | warm (same settings) | T137 | docked | opening and door | script end (533 s) | clean | yes |
| 1345 | t137-v13-v14 | cold with EDEN_UP_NEW_WAIT_MS=15000 (the v13 settings otherwise) | T137 | docked | opening and door | crash (557 s) | crash after the door | yes |
| 1346 | t137-v13-v14 | cold with EDEN_UP_NEW_WAIT_MS=15000 (second start of the pair) | T137 | docked | opening and door | crash (568 s) | crash after the door | yes |
| 1347 | door-d1 | b1 baseline (cold; EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_BIG_STACKS=1 + EDEN_UP_BUILD_BURST_LOG=1) | T137 | docked | short door route | script stopped (169 s) | stopped before the door | no: the script timed out waiting for the house in the cold load, so it never reached the door measure; used only as a scale for compile sizes |
| 1348 | door-d1 | b2 baseline (cold, same settings) | T137 | docked | short door route | script stopped (169 s) | stopped before the door | no: the script timed out waiting for the house in the cold load, so it never reached the door measure; used only as a scale for compile sizes |
| 1354 | door-d3 | c0 control (cold, no fix switch; EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_BIG_STACKS=1 + EDEN_UP_BUILD_BURST_LOG=1) | untagged (13 Nov build a) | docked | short door route, long wait | script stopped (209 s) | control, door look timed out | yes |
| 1355 | door-d3 | f1 fix arm (cold, EDEN_NX2_RADV_COPY_PROP_FREE=1) | untagged (13 Nov build a) | docked | short door route, long wait | script stopped (193 s) | fix on, door look timed out | yes |
| 1356 | door-d3 | f2 fix arm (cold, EDEN_NX2_RADV_COPY_PROP_FREE=1) | untagged (13 Nov build a) | docked | short door route, long wait | script end (215 s) | clean, through the door | yes |
| 1357 | v16-v17 | cold full first start (EDEN_UP_NEW_WAIT_MS=2000 + EDEN_NX2_RADV_COPY_PROP_FREE=1) | untagged (13 Nov build a) | docked | opening and door | script end (603 s) | clean | yes |
| 1358 | v16-v17 | cold full first start (same settings) | untagged (13 Nov build a) | docked | opening and door | script end (602 s) | clean | yes |
| 1365 | v16-v17 | cold full first start (same settings + EDEN_UP_DRIVER_CACHE_EVERY=128, which times every driver cache write) | untagged (13 Nov build b) | docked | opening and door | script end (596 s) | clean | yes |
| 1367 | boot-fs | w0 control warm-up (play settings v3.1, docked) | untagged (13 Nov build c) | docked | opening and door | script end (547 s) | warm-up | no: warm-up start, not counted by the kit's own plan |
| 1368 | boot-fs | control (play settings v3.1, docked) | untagged (13 Nov build c) | docked | opening and door | script end (548 s) | clean | yes |
| 1369 | boot-fs | B1a (control + EDEN_UP_HLE_REPLY_BUFFER=1, EDEN_UP_HLE_OOM_RETRY=1, EDEN_UP_DOOR_WAIT=1, EDEN_UP_BUILD_GIVE_BACK=1, EDEN_UP_HEAP_STEAL=2, EDEN_UP_JIT_SITE_SHARDS=1, EDEN_UP_IR_FREE=1, EDEN_UP_IR_FREE_RUNTIME=1) | untagged (13 Nov build c) | docked | opening and door | script end (549 s) | clean | yes |
| 1370 | boot-fs | B1b (control + EDEN_UP_DECODE_KEPT_LEVELS=2, EDEN_UP_WRITEBACK_BANDS=1, EDEN_UP_RADV_OOM_LEND=16, EDEN_UP_SKIP_STALE_UPLOADS=1, EDEN_PIPELINE_MEMORY_GATE_WORKERS=1, EDEN_UP_HEAP_RESCUE=1, EDEN_UP_PACK_ON_REFUSAL=1, EDEN_UP_AHEAD_READ_SYNC_AUTO=1) | untagged (13 Nov build c) | docked | opening and door | script end (545 s) | clean | yes |
| 1371 | boot-fs | B2 cold store (control + EDEN_UP_SHADER_PREP_SOURCE_STAMP=1, EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1, EDEN_UP_MESH_CACHE=1, EDEN_UP_FAST_TRANSLATE=1, EDEN_UP_EVICT_KEEP_SSBO=1) | untagged (13 Nov build c) | docked | opening and door | script end (548 s) | store fill, not comparable | no: cold shader store against warm controls: the plan's own read says this start is a warm-up, not a data point |
| 1380 | t160-start | s1 first start on T160 (play settings v3.3, handheld, 1x; Continue from a house save) | T160 | handheld | door and arrival, cold | script end (252 s) | clean | yes |
| 1381 | t160-start | s2 second start on T160 (same settings) | T160 | handheld | door and arrival | script end (213 s) | clean | yes |

## What each kit tested, and what it showed

**t130-default and t130-pair, 12 Nov: what a new player meets on T130.** With the default settings 0 of 3 first starts got past the black screen after the opening: one crashed on garbled draw commands, two froze. All three second starts then ran out of memory at the house door (two in the file-service thread, one in the graphics driver). With the switch pair, 1 of 1 cold start got through the black screen (about 25 to 30 s with almost no picture) and played the long scene with no garbled commands, but the game then crashed on a CPU thread before the door, and the warm start died at the door. One run is no proof (p = 0.25 against the defaults); the second read says the door wall is a separate, memory problem. The fast settings file (run1241 and run1242) also ended in a crash, in both starts.

**t134-v6, 12 Nov: the pair as base, then eight fixes.** 6 of 6 starts got past the black screen with the pair (0 garbled commands), but only 1 of 6 got through the door (run1273, the third start of the pair-only group). The eight fixes acted as built (about 218,000 reply-buffer allocations saved, 321 MiB less held at the first 3D scene, frame waits that finished) yet saved no start; each crash moved to a request no fix guarded. Two leads were named: about 1.4 GiB of empty heap pages kept after a first start, and a 600 to 800 MiB heap wave 2 to 4 s after the door press.

**t134-v7, v8-v9, v10-v11, 12 Nov: fewer builders and memory hand-backs.** v7: two builders removed the door wave on warm starts (0 of 4 with a burst against 5 of 6 with eight), and 7 of 9 starts got through; the one cold pass (run1291) was a near miss. v8 repeated it with the memory wait and the rescue added: 1 cold start through, 1 crash, and neither new switch ever fired. v9 (same settings): both cold starts crashed. v10 added the two IR_FREE lines: both cold starts got through (r1 needed 214 rescued heap requests) but neither had memory to spare. v11 repeated v10's settings: both cold starts crashed. Over the day, true first starts on these settings reached the script's end in 5 of 14 and none with memory to spare; every warm second and third start from v7 to v11 got through to the script's end (16 of 16).

**untagged-v12, t137-v13-v14, 12 and 13 Nov: naming the wave.** The first measuring lines were lost (written to no collected log). The wave test on the 12 Nov build showed no wave with the emulator's own translation only (run1339), the driver-only arm never got to the door (run1338, not counted) and the cold control (run1337) had both surges. On T137 the call-stack lines named the cause: each wave is one mesh pipeline build inside the graphics driver's shader compiler, up to about 870 MB for under a second. A 15 s memory wait (v14) was served once but both cold starts still ended 24 to 26 s after the door press.

**door-d1, door-d3, v16-v17, 13 Nov: the driver fix.** With EDEN_NX2_RADV_COPY_PROP_FREE=1 the eight biggest mesh compiles fell from 347 to 909 MB to 78 to 89 MB with the same build times and an unchanged picture. Both full cold first starts on it (run1357, run1358) and a third with cache-write timing (run1365) reached the script's end, with outside memory still down to 12 and 3 MiB at the arrival.

**boot-fs and t160-start, 13 Nov.** Three groups of memory switches on a first-start route: all five starts reached the script's end and none was better at the low point outside the house; B1b showed about 300 MiB more free in the opening (one start). Two T160 handheld starts both reached the script's end at about 31 fps median.

## What it does not show

- A rate: each cold group is one to three starts, so a pass or a crash is an event, not a probability.
- Whether any single switch helps: most groups changed several lines at once, and several switches never fired.
- Anything about the player's real first minutes after the arrival outside the house: the scripts end 30 to 60 s after the door.
- Hands-on play: all runs are scripted starts with the test save discarded.
- Consoles other than a base PS5, and other firmware.

## Where the verdicts come from

The kits' own read notes and second reads survived for most of the groups (t130, t134 v6 to v11, v12 to v14, d3 and v16); for run1365, the boot-fs round and the T160 pair only short result lines and the runner's endings survive, so those notes are mechanical. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
