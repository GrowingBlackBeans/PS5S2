# A WARM control start (from 18 Nov 2026)

Exactly `CONTROL-RUN-STEPS.md`, with one difference: **instead of setting the caches aside, restore the whole cache
from the runWS2 copy (step 0 below).** A warm start reuses the store built in runWS2 (shader set prepass, on the
alpha, on our own console; no store or cache is shared between people). Everything else - the env from the run folder, logs aside,
test-boot-once, press nothing, test-quit, copy back flat - is the same.

## Store only, whole cache restored (decided 18 Nov)

Every warm start begins from the state right after runWS2, byte for byte. runWB1 was in that state (store 80,770,
36 own records at boot, Total Pipeline Count 37). Two starts were not, and are kept as data, not controls:
`runWB2-played` (after WB1's play: 820 own records) and `runWB2-n80798` (after a restore of the GROWS files only:
the store itself had grown to 80,798). So the store can change too, and before EVERY warm start, step 0:

0. **Restore the whole cache from the runWS2 copy.** Once, first: `sh make-warm-restore.sh` builds `warm-restore/`
   (all 27 files, about 2.1 GB, checked). Then, on the console, with the app closed:
   a. Delete the folder `/data/eglantineps5/user/cache` and the folder `/data/eglantineps5/cache`, whole.
   b. Upload the `user` and `cache` folders from `warm-restore/` into `/data/eglantineps5/`.

   Nothing to pick file by file, and nothing to lose: the store and its recipe come back from the copy.
   The log then shows the restore worked: `store prep_5093ab9e reused (80770 pipelines)`, `80770 pipelines known`,
   `3 records read (3 own`, and `Total Pipeline Count: 4` (runWB2, the first restored start). Anything else and
   that start is not a control. (runWB1 read 36 and 37: the console held more own records than the WS2 copy
   caught, all 36 already in the store; it is kept as control 1, see runWB1/NOTE.md.)

## Before each start (app closed)

1. **Apart from step 0, do NOT rename or delete `/data/eglantineps5/user/cache` or `/data/eglantineps5/cache`.** They
   hold the store, and also the recipe it is built from (`user/cache/shader/0400486024dec000/oot-v131072-cache-v54.nx2recipe`; runWS1 built nothing
   because setting the caches aside had taken it away).
2. Rename `/data/eglantineps5/logs` to `logs.before-<this run>`. The app makes a new one.
3. Create an empty `/data/eglantineps5/test-boot-once`.
4. The route's save on the console as the newest entry (save-exports/<route>/), its script in /data/eglantineps5/.

## The start, and after

5. Open the app, press nothing. Quit as each run folder's header says (village: 10 s after the title screen is back).
6. Copy back, flat: `user/log/eden_log.txt` and everything in the new `logs/`.

## What makes it count

The log must say `store prep_5093ab9e reused (N pipelines)` with **the same N in every warm start** (the scorer reads
this as `cache_class: warm`; a different N means the store changed between starts, and that start is a different
comparison key). Then `control_eligible: true` as for a cold start. The warm floor of a scope is its four warm starts,
compared with its four cold starts on the same route.

Store check, 19 Nov: settled. WV1's store files matched the copy, but WV1's close never finished (Vampinity, PR #20).
runL1C's close finished (the shutdown driver-cache write is in its log), and its five small store files (`.idx`,
`.build`, `.shader_set_done`, `prep_stores.txt`, `prep_shader_set.stamp`) match `warm-restore/` byte for byte:
a warm start that closes cleanly leaves the store unchanged. (L1C ran the L1 arm, whose two switches don't touch the
store; its route was quit early, which doesn't bear on the close.) Step 0 is still needed: the driver's and the app's
own caches do change.

Note: the app adds to its pipeline cache when the game stops, and the driver to its own. Without step 0 a warm start
inherits every earlier one (runWB2 built 6 shaders in play where WB1 built 199), and N doesn't show it: N counts
only the store. Step 0 and the boot lines above are what keep the warm starts alike.

Where the starts named here are: runWB1-4, runWB2-played, runWB2-n80798 and runWK1-4 are filed in
`sessions/2026-11-18/runs/`; the floors and their write-ups in `sessions/2026-11-18/findings/` and in GHB (PR #19).
`runWS2/` stays at the top level: `make-warm-restore.sh` reads its checksum list.
