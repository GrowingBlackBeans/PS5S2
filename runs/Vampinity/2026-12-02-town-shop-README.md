# The town shop stall, 2 to 3 Dec 2026: T221p, a padded-square A/B, and first boots of T191bsq and T191bsqW (runs 2524, 2529 to 2548)

Twenty-one scripted starts that walk into the town shop, from eight small kits. Each run folder holds the logs
as they came off the console, redacted line by line (the console user number, the save-profile id, other titles in
config.json, private words); timestamps and numbers are unchanged. Each folder has its own `NOTE.md` and
`declared.json`.

## The route and the setup

- **Route** (`script.txt`): a field save, walked by minimap steering across Hyrule Field, the load into the town, then
  through the town to the shop door, in through the door and on inside ("long shop walk (sr)"; the same script as the 300 s field-load route, run longer). From run2530
  on, the route has a door ladder (`route-sr-crawl.r0c.txt`: re-looks and small nudges until the door's Open label
  shows). The fixed-view kit (runs 2541 to 2546, `route-fv.txt`) cuts the same walk: both arms walk in, stop among the
  pots, and stand there with no input to the end.
- **Console:** base PS5, docked, resolution 1x. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
  Every start ran on a test copy of the caches; the store line says the store was reused in all 21 (prep_377ded68 on
  T221p, prep_5093ab9e on the T191 builds) with no "translate differently" line.
- **Builds** (from the store line's build number = the eboot's size, and the boot trace's build date):
  - T221p: T221 plus core patch 1401, 85,423,925 bytes (Nov 28 2026 15:30:56).
  - T191b-credit: 84,780,126 bytes (Nov 30 2026 19:42:04).
  - T191bsq: T191b-credit plus core patch 1324 (padded square; the switch `EDEN_UP_L1868_PADDED_SQUARE`, off unless
    set) and core patch 1365 (10 s count lines, log only), 84,781,646 bytes (Dec 3 2026 10:21:33).
  - T191bsqW: T191bsq plus three changes behind switches (`EDEN_UP_W_HEAP_RESERVE_FIX`, `EDEN_UP_AS_UNMAP_ROUNDUP`,
    `EDEN_UP_PS5_FAST_CLOCK`), 84,787,678 bytes (Dec 3 2026 20:18:17).
- **Env** (`env.txt` in each folder is the full list):
  - T221p (R0 and the C arms of sq and fv, identical): T221p's own store-stable env, which includes
    `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1`, plus `EDEN_UP_SKIPDRAW_COUNT=1`. The P arms add `EDEN_UP_L1868_PADDED_SQUARE=1`,
    nothing else.
  - T191b-credit (run2531): play settings v4.0b plus `EDEN_TEST_DISCARD_SAVE=1` and `EDEN_UP_GPU_PASS_TIME=1` (log only).
  - T191bsq and T191bsqW: the same plus `EDEN_UP_L1868_PADDED_SQUARE=1` (play settings v4.0c). T191bsqW boot 1 adds
    `EDEN_UP_W_HEAP_RESERVE_FIX=1`; boot 2 adds all three W switches.

## The runs

"Under 5 fps" is the seconds of 5 s lines under 5 fps in the shop window; "refused" is refused images; "peak target"
is the highest render-target MiB from the shop entry to the end of the run. For the sq and fv rows, "worst" is the worst
frame over that same stretch, from the kit's summary (`sq-summary.txt`, `fv-summary.txt`); it is not `report.txt`'s
whole-run worst frame.

| run | kit | arm | build | how it ended | result | counted |
|---|---|---|---|---|---|---|
| 2524 | t221pc | R0 | T221p | script end, 792 s | **stall then went on**: about 50 s at very low fps in the shop (app ~436-477) | yes |
| 2529 | t221pr0b | R0 repeat | T221p | script stopped at the door wait (app ~389), 451 s | shop not reached (Link beside the door, the Open label never showed); 16-18 fps before, no freeze | no: walk missed the door |
| 2530 | t221pr0c | R0, door ladder | T221p | script end, 842 s | **stall then went on**: 0.2-1.1 fps for about 50 s (app ~418-479), back to 15-25 by ~484; a second dip to 4.3-4.6 fps at ~554-564 | yes |
| 2531 | t191sr | one start | T191b-credit | crash, 500 s | **stall then crash**: under 5 fps from app ~471 (0.3-2.9 fps, worst frame 8,638 ms), then `VK_ERROR_OUT_OF_DEVICE_MEMORY` on GPUBack at ~499 | yes |
| 2532 | t221psq | P p1, first try | T221p | no answer from the console, 524 s | lost just inside the shop (app ~454); 22-25 fps before, no stall | no: console stopped answering, re-run as 2533 |
| 2533 | t221psq | P p1 | T221p | script end | no stall; 0 s under 5 fps, 1 refused, peak target 1,404 MiB, worst 769 ms | yes |
| 2534 | t221psq | C c1 | T221p | script end | **stall then went on**: app ~459-521, 50 s under 5 fps, 143 refused, peak 2,123 MiB, worst 7,662 ms | yes |
| 2535 | t221psq | P p2 | T221p | script end | no stall; 0 s, 2 refused, peak 1,472 MiB, worst 869 ms | yes |
| 2536 | t221psq | C c2 | T221p | script end | **stall then went on**: app ~437-494, 51.2 s under 5 fps, 154 refused, peak 2,037 MiB, worst 15,003 ms | yes |
| 2537 | t221psq | P p3 | T221p | script end | no stall; 0 s, 0 refused, peak 1,382 MiB, worst 699 ms | yes |
| 2538 | t221psq | C c3 | T221p | script end | **stall then went on**: app ~457-507, 35 s under 5 fps, 162 refused, peak 2,028 MiB, worst 8,292 ms | yes |
| 2539 | t191bsqb | first boot 1 | T191bsq | script end | no stall; lowest 22.3 fps, worst 127 ms; store kept on the crossed-build boot | yes |
| 2540 | t191bsqb | first boot 2 | T191bsq | script end | no stall; lowest 22.8 fps, worst 94 ms; store kept | yes |
| 2541 | t221pfv | P p1, fixed view | T221p | script end | no stall; 6 refused, peak 1,230 MiB, worst 2,194 ms | yes |
| 2542 | t221pfv | C c1, fixed view | T221p | script end | no stall; 14 refused, peak 1,296 MiB, worst 3,150 ms | yes |
| 2543 | t221pfv | P p2, fixed view | T221p | script end | no stall; 1 refused, peak 1,372 MiB, worst 2,980 ms | yes |
| 2544 | t221pfv | C c2, fixed view | T221p | script end | no stall; 10 refused, peak 1,284 MiB, worst 1,692 ms | yes |
| 2545 | t221pfv | P p3, fixed view | T221p | script end | no stall; 0 refused, peak 1,176 MiB, worst 761 ms | yes |
| 2546 | t221pfv | C c3, fixed view | T221p | script end | no stall; 10 refused, peak 1,260 MiB, worst 4,873 ms | yes |
| 2547 | t191bsqwb | boot 1, heap fix on | T191bsqW | script end | no stall; lowest 21.7 fps, worst 141 ms; store kept | yes |
| 2548 | t191bsqwb | boot 2, all three W on | T191bsqW | script end | no stall; lowest 21.3 fps, worst 110 ms; store kept | yes |

For the T191-family starts, "lowest" and "worst" are over the 5 s lines from the shop entry to 150 s after it.
"Store kept on the crossed-build boot" means the new eboot's first boot reused the store with no reset line.

## What each kit tested, and what it showed

**R0 and its repeats (t221pc, t221pr0b, t221pr0c; runs 2524, 2529, 2530): one warm T221p start on its own built store.**
Both starts that reached the shop stalled there for about 50 s, right after entering, and then went on. The kit's other
checks passed: no skipped draws (0 in 18,027 and 16,840 frames), no rhythmic blink in the margins read, far terrain and
shadows present on the stills by eye. Source: the kits' gate lines and by-hand notes (`gate.txt`, `r0-gate-notes.md`,
`r0b-gate-notes.md`, `r0c-gate-notes.md`). run2529 is not counted: the walk ended beside the door.

**t191sr (run2531): does T191b-credit stall in the same shop?** Yes in this one start: under 5 fps from ~38 s after the
entry, then the app ended with `VK_ERROR_OUT_OF_DEVICE_MEMORY` on GPUBack. Source: the kit's read (`read-t191sr-r0.txt`).

**t221psq (runs 2532 to 2538): does `EDEN_UP_L1868_PADDED_SQUARE=1` take T221p's shop stall away?** Six starts
alternating P C P C P C, P first, on one store (2532 was lost to the console and re-run as 2533). Result: **shop stall P
0 of 3, C 3 of 3**; median refused images P 1 v C 154, median peak target P 1,404 v C 2,037 MiB. With 3 v 3 that is a
lead (one-sided p about 0.05), not proof. Source: the kit's summary (`sq-summary.txt`). The clips then showed the arms
parted inside the room: P walked on behind the guard to the shelf, C lost walk time in its stall and stayed among the
pots (the fv kit's view check, `view-calibration.txt`). So the numbers fit both "the switch takes the stall away" and
"P looked at a lighter view".

**t221pfv (runs 2541 to 2546): the same A/B with a fixed view.** Both arms walk in, stop among the pots (C's view in
sq) and stand. A view check found each P/C pair showing the same picture (median grey difference 6.47, 4.95, 1.87;
"same" is 8.0 or less), so all three pairs count. Result: **no stall in either arm (P 0 of 3, C 0 of 3)**; median
refused images P 1 v C 10. The kit's verdict is **inconclusive for the switch**: the standing view did not reproduce
the stall, so there is no positive control. Source: `fv-summary.txt`.

**t191bsqb, t191bsqwb (runs 2539, 2540, 2547, 2548): first boots of T191bsq and T191bsqW on a test copy
of the T191 store, through the shop.** In all four the store was kept on the crossed-build boot (reused, no reset, no
"translate differently"), and the shop had no stall (lowest 5 s line 21.3 to 22.8 fps, worst frame 94 to 141 ms).
Source: each kit's read (`read-t191bsqb-r0.txt`, `read-t191bsqwb-r0.txt`) and store verdict line. Runs 2555 and 2556
(the long-walk references of 4 Dec) are in #69.

## What this does NOT show

- Every arm here is 1 to 3 starts: leads, not proof.
- The fixed-view A/B could not answer whether the padded-square switch removes the stall: C did not stall standing still.
- The T191-family shop starts (no stall in 4) and run2531 (stall and crash) differ in build and in env (the padded-square
  line). They are not an A/B of one change.
- The picture (the town-fade flash) was not judged in these starts unless the row says so.
- Nothing here changes any play settings.
