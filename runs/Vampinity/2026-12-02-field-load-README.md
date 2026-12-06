# Field-load starts of 2 to 4 Dec 2026: VMA trim, the ASTC decode timer, and a T221p v T191bsq picture check (runs 2518 to 2523, 2526 to 2528, 2549 to 2554)

Fifteen scripted starts on the same 300 s field-load route, in four small kits. Eleven run folders are in this pull
request; runs 2551 to 2554 are already in #69 and are listed here so the picture check reads as one set. Each run folder holds the logs as they
came off the console, redacted line by line (the console user number, the save-profile id, other titles in config.json,
private words); timestamps and numbers are unchanged. Each folder has its own `NOTE.md` and `declared.json`.

## The route and the setup

- **Route** (`script.txt`, route-lk-crawl, "short gate walk (lk)"): a field save, walked by minimap steering across
  Hyrule Field to the drawbridge, through the tunnel into the load to Castle Town, then the fade-in at the town gate and
  a stand there. It is the same 186-line script as the town-shop walk in the town-shop set, cut at **300 s by design**,
  so the route's later screen checks (the shop door, line 153 on) are never reached. A post-processor that asks for the route's last screen check marks these starts "never got into
  the game"; they did: the field screen check (line 46) and the load mark (line 92) were met in all fifteen.
- **Console:** base PS5, docked, resolution 1x. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Cache:** a test copy of the caches restored once per kit; the store line in every start says the store was reused
  (prep_5093ab9e on the T191 builds, 78,695 to 78,701 pipelines; prep_377ded68 on T221p, 78,823 pipelines) with no
  "translate differently" line.
- **Builds** (from the store line's build number = the eboot's size, and the boot trace's build date):
  - T191: 84,805,134 bytes, 01.219.028 (Nov 15 2026 20:47:19).
  - T191bt: a test build, T191b-credit plus patch 1404 r1 (the ASTC decode timer), 84,782,190 bytes (Dec 2 2026 18:32:37).
  - T191bsq: T191b-credit plus core patch 1324 (padded square), 84,781,646 bytes (Dec 3 2026 10:21:33).
  - T221p: T221 plus core patch 1401, 85,423,925 bytes (Nov 28 2026 15:30:56), with its own store id.
- **Env:** `env.txt` in each folder is the full list. In short: flad's control is play settings v4.0b plus
  `EDEN_TEST_DISCARD_SAVE=1` and `EDEN_UP_GPU_PASS_TIME=1` (log only, in all six flad starts). Its A arm adds
  `EDEN_UP_VMA_TRIM=1`. fldt is flad's control plus `EDEN_UP_ASTC_DECODE_TIME=1`. Block A (T191bsq) is flad's control
  plus `EDEN_UP_L1868_PADDED_SQUARE=1` (play settings v4.0c). Block B (T221p) runs T221p's own store-stable env, which
  includes `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1` (its store needs it) and `EDEN_UP_SKIPDRAW_COUNT=1`. **The two picture
  blocks differ in env on purpose:** each build runs as it was being run at the time.

## The runs

"Frames > 100 ms" counts frames over 100 ms in the load window (from the load mark to 70 s later, the kits' own rule);
"98+" is a lower bound. "Load black" is the black screen of the load, measured on the recording.

| run | kit | arm | build | how it ended | result | counted |
|---|---|---|---|---|---|---|
| 2518 | flad | c1, control | T191 | time limit (300 s) | survived; frames > 100 ms 78, worst frame 720.6 ms | yes |
| 2519 | flad | a1, VMA trim | T191 | time limit | survived; 75, worst 906.7 ms | yes |
| 2520 | flad | c2, control | T191 | time limit | survived; 101, worst 781.9 ms | yes |
| 2521 | flad | a2, VMA trim | T191 | time limit | survived; 60, worst 3,067.7 ms | yes |
| 2522 | flad | c3, control | T191 | time limit | survived; 98+, worst 1,774.0 ms | yes |
| 2523 | flad | a3, VMA trim | T191 | time limit | survived; 84, worst 2,284.9 ms | yes |
| 2526 | fldt | s1 | T191bt | time limit | survived; 73, worst 4,445.0 ms | yes |
| 2527 | fldt | s2 | T191bt | time limit | survived; 72, worst 1,047.0 ms | yes |
| 2528 | fldt | s3 | T191bt | time limit | survived; 88, worst 868.6 ms | yes |
| 2549 | t191bsqfl | block A t1 | T191bsq | time limit | clean; load black 16.3 s, worst 840 ms | yes |
| 2550 | t191bsqfl | block A t2 | T191bsq | time limit | clean; load black 16.7 s, worst 691 ms | yes |
| 2551 | t191bsqfl | block A t3 | T191bsq | time limit | clean; load black 16.5 s, worst 812 ms | yes |
| 2552 | t221pfl | block B t1 | T221p | time limit | **glitch**: near-black for 0.10 s (6 frames) in the fade-in after a 1.6 s freeze; load black 22.7 s, worst 3,684 ms | yes |
| 2553 | t221pfl | block B t2 | T221p | time limit | clean; load black 18.0 s, worst 1,388 ms | yes |
| 2554 | t221pfl | block B t3 | T221p | time limit | **glitch**: near-black for 0.07 s (4 frames) after 4.45 s of frozen picture; load black 20.3 s, worst 2,799 ms | yes |

"Survived" means the start ran to its time limit with no crash. flad and fldt did not judge the picture, so they are
not called clean or glitched here.

## What each kit tested, and what it showed

**flad (2 Dec, runs 2518 to 2523), does `EDEN_UP_VMA_TRIM=1` help the field load?** Six starts in the order C A C A C A
on one store. The rule was fixed before the run: an arm leads on a number only when all three of its starts beat all
three controls. Result (the kit's read, `fl-read.txt`): **no lead** on any of the three numbers. Free memory at the
black was A 1028/902/1024 v C 972/1024/1050 MiB; the highest vma_slack was A 491/407/446 v C 470/598/592; frames > 100
ms A 75/60/84 v C 78/101/98+. A desk read of the same logs found that the slow frames in the load go with the texture
cache's "out of device memory" lines (r 0.88, n = 6) and not with GPU pass time. It also says that with n = 6 the memory
reading is not settled.

**fldt (2 Dec, runs 2526 to 2528), how long do ASTC decodes take in the load?** One arm, three starts, with the
decode timer build. The kit's read (`fldt-read.txt`, recounted once by a second reader) is that the ASTC decode burst is
not the main cause of the slow field load. At least 48, 38 and 68 of the frames over 100 ms sit outside the burst,
mostly in a settle phase of about 25 s after it.

**Field-load picture A/B (3-4 Dec), block A runs 2549 to 2551 on T191bsq, block B runs 2552 to 2554 on T221p.** The
same route, seconds, config and save; three starts each. Every recording went through a junk detector over the load and
the fade-in, and every flagged spot (plus the fade-in of run2553) was checked frame by frame by eye. **T221p showed a near-black picture for 0.07 to 0.10 s in 2 of 3 starts**, both in the dim fade-in inside
the gate arch, 2.8 and 4.5 s after the load black ended, each right after the picture had stood still (1.6 s and 4.45 s).
**T191bsq showed none in 3.** T221p's load black was also longer (18.0 to 22.7 s against 16.3 to 16.7 s) and its worst
frames higher. Source: the frame-by-frame clip notes of both blocks; the kits' own reads (`read-fla-t1..t3.txt`,
`read-fl-t1..t3.txt`) give the store gate and the stills.

## What this does NOT show

- Three starts per arm is a lead at most, never proof. flad's rule says so itself.
- The two picture blocks ran different envs and different stores, so the 2 of 3 v 0 of 3 cannot be put on the build
  alone. Whether T221p's dropout is the same artefact as the town-fade flash seen on other builds is not settled here.
- flad and fldt did not judge the picture.
- `EDEN_UP_GPU_PASS_TIME=1` is log only but not free: it adds work inside the load being measured. It is in every T191
  start here, so it is shared by both arms of flad.
- Nothing here changes any play settings.
