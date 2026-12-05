# Whole-game shader set builds of 1 and 2 Dec 2026, and their proof starts (runs 2512 to 2517, 2525)

Seven starts from two kits that each build a whole-game shader store on their own test copy of the caches. The T191
kit then checks that its built store is kept on the next boot; the T221p kit's proof start checks that T191 still reuses
the T191 store in that kit's copy after T221p's build. Each run folder holds the logs as they came off the console,
redacted line by line (the console user number, the save-profile id, other titles in config.json, private words);
timestamps and numbers are unchanged. Each folder has its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, docked, resolution 1x. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** (from the store line's build number = the eboot's size, and the boot trace's build date):
  - T191: 84,805,134 bytes, 01.219.028 (Nov 15 2026 20:47:19), store id src7f9773 (418 files), store prep_5093ab9e.
  - T221p: T221 plus core patch 1401, 85,423,925 bytes (Nov 28 2026 15:30:56), store id src559e67 (419 files), its own
    new store prep_377ded68.
- **Set starts** (S1, S2, SS1, SS2) add the set lines to the env: `EDEN_UP_SHADER_SET=1`, `EDEN_UP_SHADER_SET_PREPASS=1`,
  `EDEN_UP_PREPASS_ALL_CORES=1`, `EDEN_UP_PREPASS_CACHE_WAIT_S=120`, `EDEN_UP_PREPASS_BACKGROUND_AFTER_S=600`,
  `EDEN_UP_SHADER_SET_PREPASS_MAX_S=8400`, `RADV_PS5_DISK_CACHE_STATS=1` (T221p also `EDEN_UP_SKIPDRAW_COUNT=1`). The
  pass runs at the title screen and is cut at 8,400 s, so **a set start never reaches gameplay, by design**. Its result
  is the pass's own done line, not a play result. A later set start does only what the earlier one left.
- **Proof starts** (P1R, PC1) are plain T191 starts: play settings v4.0b plus `EDEN_TEST_DISCARD_SAVE=1` (PC1 also
  `EDEN_UP_FAULT_LOG=1`). P1R boots on the store the T191 set starts built (78,695 records). PC1 boots on the T191
  store already in the T221p kit's copy (prep_5093ab9e, 78,758 records at boot), not on the one S1/S2 built. The T191
  kit's S1 booted on a copy of the caches with the T191 store left out, so the pass built it from empty.
- **Routes:** the set starts and PC1 use field routes from a field save (`script.txt` in each folder: the T191 set
  starts and PC1 the field-to-past-field route, the T221p set starts route-field); P1/P1R use the 300 s field-load
  route (route-lk-crawl, "short gate walk (lk)"), which is cut at 300 s by design.

## The runs

| run | kit | arm | build | how it ended | result | counted |
|---|---|---|---|---|---|---|
| 2512 | t191s | S1, set start | T191 | stopped at the title wait, 8,667 s | store from empty: 40,049 of 77,557 keys taken (40,042 kept, 7 failed) in 7,757 s, 37,508 left: PARTIAL at the time cap; 41,187 records | no: set start |
| 2513 | t191s | S2, set start | T191 | stopped at the title wait, 6,118 s | booted on 41,187 records; the last 37,508 keys (37,507 kept, 1 failed) in 5,837 s: COMPLETE, 78,695 records | no: set start |
| 2514 | t191s | P1, proof start | (not started) | the console did not answer | not run; no app logs, only the setup files | no: never started |
| 2515 | t191s | P1R, proof start again | T191 | time limit (300 s window), 305 s | store KEPT: reused (78,695 pipelines), 1,138 of its own records compared at boot, no reset line; no crash | yes |
| 2516 | t221pc | SS1, set start | T221p | stopped at the title wait, 8,645 s | new store from 0: 39,435 of 78,789 keys (39,424 kept, 11 failed) in 7,767 s, 39,354 left: PARTIAL at the time cap | no: set start |
| 2517 | t221pc | SS2, set start | T221p | stopped at the title wait, 6,475 s | booted on 39,435 records; the last 39,354 keys (39,351 kept, 3 failed) in 6,220 s: COMPLETE, 78,789 records | no: set start |
| 2525 | t221pc | PC1, T191 proof start | T191 | script end, 499 s | proof passed: T191 reused prep_5093ab9e (78,758 pipelines, the kit's floor 78,700) on the T221p kit's copy after T221p's build | yes |

The pass rates: T191 5.2 and 6.4 keys a second, T221p 5.1 and 6.3 keys a second (8 pass threads on T191, 12 on T221p).

## What it showed

- **T191 can build its own whole-game store in two set starts** (about 3.8 h of pass time) and **keeps it on the next
  boot** (P1R: reused, 1,138 own records compared, no reset). Source: the kit's set gate and proof gate lines
  (`gate-t191s-s1.txt`, `gate-t191s-s2.txt`, `gate-t191s-p1r.txt`).
- **T221p built its own new store** (prep_377ded68, 78,789 records) the same way in two set starts. Source: the kit's
  gate (`gate.txt`, set-result files). T221p's warm starts on this store are in the town-shop set (run2524 on).
- **T191 still reused its store after T221p's build** on the T221p kit's copy: PC1 reused prep_5093ab9e (78,758
  pipelines, at or above the kit's floor of 78,700) with T191's id and build (the kit's verdict PROOF PASSED). This is
  the T191 store that was already in that copy, not the one S1/S2 built.

## What this does NOT show

- Nothing about play: the set starts stay at the title, and the proof starts were read for the store only (the picture
  was not judged in these seven).
- One proof start per store. "Kept" was shown once on a copy, not on many boots.
- No proof start on T221p's new store in this group (its warm starts are in the town-shop set).
- This group holds no before-count for the T191 store in the T221p kit's copy, so PC1 shows "still reused", not
  "unchanged".
- run2514 never started (the console did not answer); its folder has the setup files only.
- Nothing here changes any play settings.
