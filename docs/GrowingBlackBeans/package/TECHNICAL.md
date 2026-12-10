# Green Hat Boy: technical guide

How the machinery works: builds, envs, runs, the log toolkit, scripted routes, and the GHB repo. Read
`OVERVIEW.md` first for the what and why.

**Paths:**
- **PKG** = `~/Desktop/work/EglantinePS5-package`
- **GHB** = the GreenHatBoy clone (see §7)
- Everything was last checked on 15 Nov 2026. If a path or command here is wrong, fix this file.

## 0. The shared regime comes first

Since 15 Nov the measuring is shared across all three of us, agreed in chat and, since 16 Nov, written
in the repo as GHB **`docs/MEASURING.md`** (local copy: `MEASURING.md`). One control (T186 + play
settings v4.0, nobody edits it), **controlled routes — four scopes of breadth, each with its own
control arm**, one scorer (one command, the same row every time), one regression gate. **A test changes
exactly one line from the control.**

**We run the control ourselves from 16 Nov.** The alpha is installed over our own build line and the
two control starts are `runAC1` and `runAC2`, copies of Vampinity's run1637 and run1638. Our control
env is the alpha zip's `env.txt` with one value changed — `EDEN_GUEST_SWAP_AHEAD_MIB=2048`, which the
release notes prescribe for firmware 13.x — plus `EDEN_TEST_DISCARD_SAVE=1` and the script line. His
`EDEN_TEST_BOOT` (the game's own id; it boots the game straight from the app) is left out, since we launch by hand. The caches are set aside before each start — renamed, never deleted — so every start is a first start like his. Each run folder's README has the full diff.

Parts of it already exist, split between people: `index.csv` is most of the results table, Vampinity's
`field-to-past-field.txt` is most of the route, and he already gates every T-build.

What follows in this file is *our own* machinery — how we build, run and analyse. That part stays
ours; Vampinity and waveydude keep theirs (GHB discussion #9). Do not let the two blur: when a number
is going to be compared with someone else's, it has to come from the shared control and route, not
from our everyday env.

**Build changes go in by pull request into `develop`** (agreed in chat; the branch does not exist
yet). Notes, runs, docs and packed runs still go straight to `main`.

## 1. The loop at a glance

```
 build (Docker, §2) ─► PKG/t134-gbbN/ ─► user installs it on the PS5
 env   (§3)         ─► PKG/runXX/env.txt ─► user copies it over PPSA98515/env.txt (the app folder)
 run   (§4)         ─► user plays or runs a script ─► copies eden_log.txt + logs/ back into PKG/runXX/
 analyse (§5)       ─► eglog tools on PKG/runXX/
 share  (§7)        ─► pack into GHB runs/, docs, posts (each with the user's OK)
```

**The user does everything on the console:** installing builds, copying envs, scripts and logs, and
playing. We never touch the console. We prepare folders with clear instructions in each `env.txt` header.

## 2. Builds

### Where

- **Container:** a Docker container named **`eps5-build`** (image `eps5-build-image`) on this Mac, always
  running. Use it with `docker exec eps5-build bash -lc '…'`.
- **Source tree:** **`/work2/Eglantine-PS5-`** inside the container.
  - Remotes: `origin` = `Vampinity/Eglantine-PS5-`, `viejunerd` = upstream.
  - Our branch: **`gbb-t134`**. It's Vampinity's T134 plus our patches. The base commit is `a77525f`,
    "Rebase onto T134 … by 3-way merge". Builds are commits on it: `t134-gbbN: <patch> …; <version>`.
  - The emulator source (Eden) is the **`Eglantine` submodule**, pinned. The build reads its working tree
    with the patches applied.
  - The repo's own docs are `docs/BUILDING.md` and `Makefile` (`make help`).
- **Patches:** **`tools/eglantine-patches/NNNN-name.patch`**, 521 of them in numbered order.
  - Ours are `09xx-gbb-*` (0913-0935, plus 0937). **Patch numbers are shared across all three of us:**
    check waveydude's `patches/waveydude/` and Vampinity's series before taking one. Ours was 0936 until
    16 Nov, when his own 0936 turned up on an unmerged branch and we moved to 0937.
  - waveydude's two-frame guard is `0927-waveydude-…`. Vampinity's ports are mostly 05xx-06xx in his T-builds.
  - `tools/apply-eglantine-patches.sh` applies them in order, and is safe to run again.
- **Kept outside the tree:**
  - unstripped symbols: `/work2/keep/<build>-llvm-pie.elf` (needed to read sampler files);
  - build logs: `/work2/build-<name>.log`.

### How to make one (what we did for t134-gbb5 … gbb9)

1. **Standing rule first.** Fetch GHB, read `AGENTS.md`, search for overlap (`docs/Vampinity/BUILDS.md`,
   `SWITCHES.md`, `patches/*/README.md`, open branches). Tell the user what already exists.
2. **Write the change in the tree.** Our conventions:
   - behind a new switch, **off by default**, so that unset changes nothing;
   - one log line at first use, naming the switch;
   - a host test (`test-*.cpp`, compiled with `g++ -std=c++20` in the container) for any logic that can be
     tested off the console.
3. **Make the patch file** from the tree's diff as `tools/eglantine-patches/09NN-gbb-<name>.patch`. Check it
   with `git apply --check --reverse`.
4. **Bump the version:** `contentVersion` in `sce_sys/param.json`. Ours are `01.219.9NN`, one per build. The
   console's boot trace prints it, so `checkrun.py` can tell which build made a log.
5. **Build, in the background.** It takes a long time; poll the log for `BUILD-EXIT=`:
   ```
   docker exec -d eps5-build bash -lc 'cd /work2/Eglantine-PS5- && export EDEN_SKIP_SOURCE_CHECKS=1 && { bash tools/prepare-build.sh && bash tools/build-package.sh release; } > /work2/build-<name>.log 2>&1; echo "BUILD-EXIT=$?" >> /work2/build-<name>.log'
   ```
   The output is `build/release/PPSA98515/` (the app folder: `eboot.bin`, `sce_sys/`, `sce_module/`, …).
6. **Verify** that each new switch is in the eboot:
   `strings -a build/release/PPSA98515/eboot.bin | grep -c '^EDEN_…'`. Check the version in `sce_sys/param.json`.
7. **Keep the symbols** (copy the `*llvm-pie*.elf` to `/work2/keep/<build>-…`), then commit in the tree as
   GrowingBlackBeans, with the message `t134-gbbN: <patch> <what>; <version>`.
8. **Copy it out:**
   `docker cp eps5-build:/work2/Eglantine-PS5-/build/release/PPSA98515 PKG/t134-gbbN`.
   Older shared zips (`t134-gbb9.zip`, the cache for collaborators) are in `archive/shared-zips/`.
9. **Write `PKG/gbbN/README.md`:** the patch, the switch, what it logs, what was tested and what wasn't, the
   commit and the symbols path. The public copies go to GHB `patches/GrowingBlackBeans/t134/` and
   `docs/GrowingBlackBeans/build-t134-gbbN-*.md` on the user's OK.
10. **Tell the user** the build is ready and what it needs on the console.

**Installing on the console is the user's step.** The exact method isn't written down yet; **user: please
add it here.** The repo also has `make install PS5_HOST=<address>` (FTP, copies only what changed), which
we've never used.

**A fresh checkout needs the patch step first (17 Nov).** `tools/apply-eglantine-patches.sh` applies
`tools/eglantine-patches/*.patch` to the **Eglantine submodule's working tree**, which is what the build
reads, and the port script's text anchors only exist afterwards. In `/work2/Eglantine-PS5-` this has been
done since before any of our builds, so the step is invisible — in a new clone, skipping it fails
configure at `headless/vulkan.cmake:12` with `RuntimeError: Shader cost anchor changed: EmitSPIRV(...)`
and a run of `[ANCHOR-SKIPPED]` lines. Run it, then `prepare-build.sh`.

**Rebuilding one of Vampinity's published builds (17 Nov, how a186-gbb1 was made).** GHB `source/` holds
no full trees, only the change between one build and the next, so a published build is reached as a
chain. Each `source/T<n>/README.md` gives the tree hash to verify against, which covers the submodule
pin too.

1. Clone the container's checkout so the working tree in use is untouched:
   `git clone --no-hardlinks /work2/Eglantine-PS5- /work2/<new>`, then check out the commit that holds
   the pure base tree (`2a50c29`, "T134 source (Vampinity, GHB source/T134)", tree
   `33f79925bc6a494155a8248ecba657055e1f5a93`).
2. The submodule comes from the existing checkout's object store; git refuses a file-path submodule
   clone unless told: `git config submodule.Eglantine.url /work2/Eglantine-PS5-/.git/modules/Eglantine`
   then `git -c protocol.file.allow=always submodule update --init`. T134 → T186 never moves the pin.
3. Apply `source/T<n>/t<prev>-to-t<n>.diff` in order (the whole-change file; `front-*.diff` is a subset
   of it), and after each one check `git add -A && git write-tree` against that README's hash. T180,
   T181, T182, T183, T184, T185, T186 all matched on 17 Nov, ending at
   `b61e7cd93a7f6970a8ea7a59f57c7a1e25394df6` — the alpha.
4. Then the patch step above (643 patches at T186, ending with its own 1090, 1091, 1100 and 1101),
   `.deps` symlinked from the existing checkout, and `EDEN_CPM_CACHE_SEED` pointed at its package cache
   so nothing is downloaded again. A fresh checkout builds cold: budget hours, not minutes.

**Moving to a newer base** (e.g. Vampinity's T185 for the Lichii ports): branch from his tag, re-apply our
09xx patches by 3-way merge, and park any that his series now covers. That's what the T120 → T134 rebase
did (0916 and 0927 were parked then). Name the builds `t185-gbbN`.

**Installed now:** the alpha T186 (`alpha-T186/`), the shared control. `t134-gbb10` stays at the top to reinstall; `t134-gbb9` and older builds are in `sessions/*/builds/`.

**Other people's builds:** Vampinity's T-builds and waveydude's W-builds come as packages to install as
they are. For example, `GreenHatBoy-W33-13.60-GBB-Tester.zip`, now in `archive/collaborators/waveydude-W33-2026-11-14/`.

## 3. Envs

- **`env.txt`:** one `EDEN_…=value` per line (plus a few `RADV_`/`MESA_` ones). `#` lines are comments. It's
  read at boot from the **app folder**, `PPSA98515/env.txt` (`Eden::AppFile("env.txt")` in `headless/main.cpp`).
  Before it, the app applies `/data/eglantineps5/config/env.txt` — the *Testing switches* chosen in
  Settings → Diagnostics. The app folder's file wins on a clash, but a switch only the testing-switches
  file sets **stays on**, so keep that file empty or set aside for any control run. (Corrected 16 Nov:
  this line used to say `/data/eglantineps5/env.txt`, which nothing reads.)
- **Every run folder has its own `env.txt`, with a header that says:**
  - which build it's for;
  - what changed from everyday, and why;
  - what to do on the console;
  - what to copy back.

  The user follows the header, so make it complete and plain.
- **Play on the alpha (since 20 Nov):** `runPlay5/env.txt` is `env-control/env.txt` without its three `EDEN_TEST_*`
  lines (saves kept, no auto-boot, no script) plus LP1's three switches. It's for play only, and LP1 is not adopted.
  After play, restore the whole warm cache (`WARM-RUN-STEPS.md` step 0) and put `env-control/env.txt` back before
  any measured start: play writes new shaders into the caches.
- **The everyday env** (before the alpha) was the user's normal play settings, e.g. the settings part of `runPlay4/env.txt`:
  - two frames ahead (`EDEN_UP_AHEAD_TWO=1`), two guard slots, the load wait;
  - vitals on;
  - adopted fixes, each with a comment saying when and why it was adopted.

  Older history is in `archive/envs-2026-11-12/env-current/env.before-*.txt`.
- **The master list of switches** (what each does, in which build, verdicts) is GHB
  `docs/Vampinity/SWITCHES.md`. Search it before suggesting a switch.
- **Log-only switches** add measurement without changing behaviour. Their costs are in
  `gbb-tools/eglog/LOGS.md`.
- **Never in a play env:**
  - `EDEN_TEST_DISCARD_SAVE` (throws the saves away);
  - expensive timers such as `EDEN_GBB_BACK_CALLS` (+25%) or the thread profiler (+12%), unless the run is
    about them.
- **`checkrun.py` compares `env.txt` with the `EDEN_GBB_ENV` line in the log,** which lists what the
  process really had.

## 4. Runs

**Control starts follow the run contract** (from 16 Nov): `CONTROL-RUN-STEPS.md`, the env in
`env-control/`, a `declared.json` per run, the game booting itself (`EDEN_TEST_BOOT` + an empty
`test-boot-once`), the app closed with `test-quit`, one flat folder back. Score with
`gbb-tools/stk/stk_score.py` (the same as GHB `tools/stk/` in PR #11); a control start must read
`control_eligible: true`.

**Since 25 Nov, batches run on the runner** (Vampinity's PR 38 at 31ace18, on a Pi cabled to the PS5): see
"Changes of 25 Nov 2026" below. The hand steps above still hold for single starts and for play.

- **Naming:** `run<Letters><n>`, letters per experiment: `GP`/`GT`/`GS` for the anatomy counts, timers and
  submissions; `KW` recorded walk; `KS` scripted starts; `Play` long play; and so on. New runs are prepared
  at the top of PKG. After a session closes they move to `sessions/YYYY-MM-DD/runs/`.
- **On the console:** the app folder holds `env.txt`; `/data/eglantineps5/` holds the scripts (`kokiri-four-stops.txt`), `config/`, `user/`, `logs/` and
  the caches.
- **Reading a start's end (22 Nov):** this game's normal quit logs `SetTerminateResult ... 2010-0212` and
  `Userspace PANIC`; it is not a crash (every control has it). The close lines (audio closed, cache saved) follow
  ~1 s later. A log that stops right after the panic was copied before the app closed (`end_kind log_cut`, not
  eligible): copy only at the PS5 home screen. `EDEN_TEST boot_skipped reason=not_armed` in stderr means
  `test-boot-once` was missing and the game never started (empty `eden_log.txt`).
- **What comes back:** `eden_log.txt` plus `logs/`. `logs/` collects every session's dumps unless
  `EDEN_GBB_LOG_SESSION=1` is set, which gives this session its own `logs/s<stamp>-<pid>/`.
- **Capture video:** PS5 recordings (VP9 `.webm`) are needed for STEER points and the flash meter. They say
  1920x1088 in the header but decode to 1920x1080.
- **Disk space:** the Mac's disk is tight. When filing runs, hard-link byte-identical files first (the
  console's old dumps repeat in every run folder; 7 GiB on 14 Nov).

## 5. The log toolkit (STK = `~/Desktop/work/gbb-tools/eglog/`)

**Read `LOGS.md` (every log line, switch, cost and pitfall) and `README.md` before analysing anything.**
The public copy is GHB `tools/GrowingBlackBeans/eglog/`.

| Tool | Use |
|---|---|
| `checkrun.py` | First, on every run: is this log from this env and build? Stale files? |
| `runreport.py` | One-page report: fps per regime, frame ms, fence wait, back busy, host GPU, hitches |
| `abcompare.py` | A/B with a noise verdict. **Needs 4 runs a side** (p floors at 0.100 at 3v3); `--live` for live-switch phases |
| `anatomy.py` | Demand against supply, per-method cost, the fit, the 30 fps budget |
| `eglog.py` | The parser everything uses (`families RUN` lists which log lines a run has) |
| `guard.py` | Copy-guard counters (`flashes.py`, `flashdet.py` retired 16 Nov to `gbb-tools/retired/`) |
| `timeline.py` | Reads `EDEN_GBB_TIMELINE` / `EDEN_GBB_FLIGHT` `.bin` files (per-frame event order) |
| `stopdrift.py` | Ring words a frame per stop across runs, and the spread. Over about 3% means it wasn't the same view, so don't pool those runs |
| `make-look.py` | Makes harness `LOOK` grids from a screenshot |
| `ingest.sh RUN ID` | check → pack → `report.md` → both indexes, in one go (`REPO=<GHB clone>`). Still audit afterwards |
| **the packer** (`gbb-tools/stk/pack_run.py`) | **New, 17 Nov.** Packs any run folder under the run contract: the facts come from the logs through the scorer (firmware, build, route and its proof, store, cache class, windows, survival), never typed; Vampinity's `tools/pack-run.py` redaction is imported, not copied, with two rules of ours added (the save-profile id, the launcher's profile name); it carries `declared.json`, `script.txt`, `boot-trace.txt` and `heap.log` as well; and it audits what it wrote, deleting the folder and exiting 2 if anything private survived. `python3 -I pack_run.py RUN --out <GHB clone>`. **It replaces `pack-gbb.py`** for new runs; the 11 Nov runs keep their old packing until they are repacked |
| `index-gbb.py` | Rebuilds `index-regimes.csv` in GHB |
| `poolwalk.py` | **8 Dec.** The pool's free space by piece at each refusal (`EDEN_REFUSED_POOL`), in time from the black |
| `vmamap.py` | **8 Dec.** Inside VMA's own maps (`mkw-vma-*.json`): slack by pool, blocks by fill, what keeps sparse blocks open, the packing bound; `sum --placed` leaves out leftover maps |
| `samples.py` | **8 Dec.** Sampler windows (`sample-*.bin`), named from the build's own ELF symbol table on the Mac (`c++filt -n`), sorted into the back's steps; `check` refuses a window from another build. ELFs: `eps5-build-tree/symbols/` |
| `memmap.py`, `uploads.py`, `threadcpu.py` | **8 Dec.** a186-gbb5's `EDEN_UP_MEM_MAP_EVERY`, `EDEN_UP_UPLOAD_BYTES`, `EDEN_UP_GPU_THREAD_CPU` lines, by stretch (`stretch.py`: walk, load, after the black). Their tests read gbb5's format strings when `GBB5_EBOOT` is set (also `GBB_ALPHA_ELF`, `GBB_CONTROL_RUN` for the other optional checks) |
| `memfree.py` | **New, 16 Nov.** The largest free block from the driver's own line (`RADV_PS5_MEMORY available_mib`), which 1,160 of the 1,324 packed runs carry against 91 for the census. `show` / `check` / `windows`, `--json`. Read its two cautions in `LOGS.md` first: the two clocks, and that its per-run minimum is biased high |
| **the scorer** (`gbb-tools/stk/`) | **waveydude's**, with our run-contract changes (16 Nov, not yet offered back): reads any run folder raw or packed, derives firmware/build/store/cache class/start/end from the logs, and scores the routes' windows from `windows.json`. `python3 -I gbb-tools/stk/stk_score.py RUN --alpha-env alpha-T186/PPSA98515/env.txt`. His original is in `stk/original/`. Changes: `stk/CHANGES.md`. Do not build a second one |

**Rules:**
- Report fps **per regime**: light (present waits under 1 ms, the game's CPU paces) and heavy (5 ms or
  more, the back paces).
- Use per-second vitals rates, never fps-derived per-frame figures.
- The first 60 s of a run is load-in; leave it out.

**Corpus reads (the user's rule, 4 Dec 2026).** Any statement about what the game or the emulator is doing in
general (where frame time goes, what limits fps, what a thread or the GPU spends, how memory behaves) is a corpus
read, not a batch read:
1. **The corpus is every set of logs:** GHB `runs/` (all authors) and every local run folder (the top level,
   `sessions/*/runs/`, `automation/*/auto-*/run*`, `archive/`).
   - De-duplicate local folders that are packed in GHB (by eden_log digest or run id).
   - List what was left out and why.
2. **Read it with the STK.**
   - The first table: `stk/stk_index.py` (scores), `eglog/eglog.py windows` (5 s windows: split, GPU time, shaders),
     `eglog/index-gbb.py` (regimes, back and host GPU per heavy frame), `eglog/runreport.py`, `eglog/anatomy.py`.
   - GHB `tools/` readers where the STK has none, for example `tools/Vampinity/anatomy/frame_split.py`.
   - Batch-local readers (`automation/batch-*/instruments.py`) only for lines no STK tool parses, and say so.
   - If the STK can't read a needed line, extend the STK (with a test) rather than write a one-off.
3. **Group before pooling.** Never pool eras: full-wait against ahead-1, the T80-T134 builds against the alpha
   T186. Group by build, route or place, regime, cache class and instruments on (profilers cost up to 25%).
4. **Every claim carries its scope:** number of runs, builds, routes, the tool that produced it. Keep measured
   apart from inferred.
5. **Where the corpus is silent,** say so, and say which run or build would answer it.

A batch read answers its own frozen question only. Until a corpus read is done, a batch finding is reported as
"in this batch".

**STK changes, 4 Dec 2026 (after the cycle-1 evaluation; details in `EVALUATION/CYCLES.md`):**
- eglog places `EDEN_GPU_TIME` in time, offered to GHB in PR #65.
- eglog's `hitches()` uses a relative rule and reports windows with a frame of 500 ms or more.
- New readers: `eglog/probes.py` (the alpha's pair, list-wait, frame-shape and per-pass GPU lines, from batch I1) and
  `stk/runner_record.py` (the runner's record of a start, which outranks the scorer's survival).
- The scorer reads `crash-summary*.txt`.

**The evaluation pipeline (4 Dec 2026): `EVALUATION/`.** Corpus reads are now a repeatable pipeline with a living report:
- `tools/snapshot.py` runs the whole corpus through the STK into `snapshots/<date>-<n>/`, with a manifest of the GHB
  commit, the tool hashes and the run digests; `tools/stk_audit.py` checks the smooth and stable readers.
- A full cycle: a sealed holistic read (Fable A), speed, smooth and stable by Claude and Fable B, Claude's join, then
  the user unseals and the two are compared on `RUBRIC.md`.
- Each batch gets a delta entry.
- `EVALUATION/CURRENT.md` is what we currently know. Read `EVALUATION/README.md` before running any part.

Older one-off scripts (bench, svcprof, jit-report…) are archived in `archive/tools-local-2026-11-10/`.

## 6. Scripted routes (test harness)

- **The harness:** `headless/test_harness.h` in the source tree, plus `headless/minimap_steer.h`.
- **Switches:** `EDEN_TEST_SCRIPT=<file in /data/eglantineps5/>`, `EDEN_TEST_RECORD=1` (records input
  as a script), `EDEN_TEST_DISCARD_SAVE=1`.
- **Commands:** WAIT, LOOK, GONE, MAYBE, END, STEER.
  - STEER points must be **whole** per-mille numbers.
  - One unreadable line stops the whole script.
- **The route set (settled 16 Nov; five scopes since 17 Nov).** One scripted route per job; don't write
  another where one exists. The five scopes of breadth are the **baseline**, **Kokiri**, **the field**,
  **the area after the field** and **a later area** — the baseline was missing from the count until
  17 Nov, although every control start so far has run it. The later area is **waveydude's to script**
  (he took it on 17 Nov). **Since 18 Nov the later area has our route** (his mountain route did not run on the
  control, and ours down the same mountain had to be retired: see "Changes of 18 Nov" at the end).

  | job | script | owner | start it needs | scoring window |
  |---|---|---|---|---|
  | **Baseline**: a brand-new start through the title, the opening, the house and into the village | `zelda-first-start-watch-wait-30s.v6.txt` (sha1 `e68ac8b551b2`, in `env-control/`). **On the control it missed the house door on 1 start in 10** (runCC4); with swap-ahead set to 12288 it missed 3 of 3, so that line, not the route alone, drives the failures (review of 17 Nov). The door step is the route's one open-loop part. v7 (retried, GHB PR #12) was tried on 17 Nov and closed — its retry walked a near miss further away. The fix is to steer the door approach from a capture of a good start; the capture is the first console job of the next session. Door check: line 117 | Vampinity (`runs/Vampinity/…run1637…/script.txt`) | any existing save, so the menu has Continue and the overwrite question shows; empty caches | village: last three 5 s lines; his T186: 22.43–22.57 |
  | **Kokiri** scope | `kokiri-four-stops.txt` | us | the house save | the four 62 s stands, lines 82/83, 144/145, 206/207, 268/269 |
  | **The field** and **after the field** scopes | `field-to-past-field.txt` | Vampinity (GHB `tools/Vampinity/routes/`) | **a field save of our own, not made yet**: autosave on the dirt path ~1 min SSE of the bridge; after the load the player stands at minimap 936,841, and `steer_point … 1/11` comes within a second of the STEER starting. Newest save, since it presses Continue then A on the top entry | field walk: line 46 met + 8 s to line 92 met; after the field: median from 70 s past the lowest 5 s line in the load. His seven T186 starts: 18.76–19.59 / 13.30–14.10 |
  | **A later area**: a lap of a village, out to the field, then the pause menu back to the title | `later-area-village-lap.v2.txt` (sha1 `9f0a63d5964a`; `gbb-tools/steer/later-area/`, GHB `tools/GrowingBlackBeans/steer/later-area/` on our unpushed branch) | us | **our village save** in `save-exports/later-area/` (just below the entrance stairs; arrow at 890,750), newest entry | the lap: line 43 met + 8 s to line 49 met; the field stand: 30-115 s after line 54. Quit 10 s after the title screen is back (the END is 2 s after the title check; LV5 missed it) |
  | **Analysis inside the field** | `field-to-past-field-stand.txt` | Vampinity | the same field save | a fixed 33 s stand before the bridge — the field's equivalent of a Kokiri stop, for `stopdrift.py` |

  Walk time on the field route varies by about 30 s between starts, so line windows up from the log's marks,
  never the script clock. Not in the set: waveydude's `wavey-kokiri-to-field-steered-v2.txt` (village exit
  into the field, 170 s on). It is unshared and only he has run it; it is the candidate for the village-exit
  edge, which no route above covers.

- **Our route:** `~/Desktop/work/gbb-tools/steer/kokiri-four-stops/`
  - `kokiri-four-stops.txt` (house → stops A-D, 62 s stands, a facing search);
  - `build.py` makes it from a recorded walk and its video;
  - `lint.py` reads a script the way the harness does, so run it before every copy.
  - The public copy, with a README and results, is GHB `tools/GrowingBlackBeans/steer/kokiri-four-stops/`.
- **STEER points from video:** Vampinity's `tools/Vampinity/steer/steer-route.py` (GHB). For PS5 captures
  pass `--picture 1920x1080+0+0`.

## 7. GHB (the shared repo) and GitHub

- **Clone:** `$CLAUDE_JOB_DIR/tmp/ghb`, or clone https://github.com/Vampinity/GreenHatBoy fresh. Always
  fetch first.
- **Auth:** per command, `GH_TOKEN=$(gh auth token --user GrowingBlackBeans)`. Push with
  `https://x-access-token:$(gh auth token --user GrowingBlackBeans)@github.com/Vampinity/GreenHatBoy.git`.
- **Commit identity:** GrowingBlackBeans with the noreply email from
  `git log --author=GrowingBlackBeans -1 --format=%ae`, never the clone's default. End messages with the
  Co-Authored-By line.
- **The identity lock (1 Dec 2026).** Two rules commits (e9c301d, 7f6a3e7) reached main with the personal name and
  email as *committer*: a rebase took it from the global git config. Now `~/.gitconfig` includes
  `~/.config/git/ghb-identity` for any clone whose remote is on `github.com/Vampinity/` or `github.com/waveydude/`.
  That file sets the GrowingBlackBeans noreply identity, and `core.hooksPath` points at
  `gbb-tools/git-hooks/pre-push`. The hook refuses a push if any commit in it has an author or committer email
  that isn't a GitHub noreply address, or the user's name. Tested 1 Dec: a clean push passed, a leaky committer
  and a leaky author were both refused, and other repos keep the normal identity. The backup is
  `~/.gitconfig.before-ghb-guard`. Still check the merge commit after every web merge (the account's email
  setting).
- **Layout:**
  - `runs/<author>/<date>-<id>/` (packed runs) + `index.csv`, `index-regimes.csv`;
  - `docs/<author>/`;
  - `patches/<author>/`;
  - `tools/<author>/`;
  - `AGENTS.md` (the repo's own rules).
- **Packing a run:**
  - `python3 tools/GrowingBlackBeans/pack-gbb.py --id <ID> --route "…" --notes "…" --author GrowingBlackBeans <GHB> <PKG/runXX>`.
    Pass the id without a date: it adds one.
    (`user/save/0000000000000000/<32 hex>` → `<profile>`).
    **The id is in upper case:** match `[0-9A-Fa-f]{32}`. A lower-case-only pattern let it into the 11 runs
    pushed on 16 Nov (fixed forward 17 Nov); `stk/pack_run.py` now catches either case and refuses.
  - `runreport.py <dir> --out <dir>/report.md`, `tools/make-index.py`, `eglog/index-gbb.py`.
  - **Audit** for name, email, `/Users/`, private repo, IPs and console-user lines. Commit. **Push only on
    the user's OK.**
- **Discussions:** read and post with `gh api graphql`. Replies go to a top-level comment with `replyToId`.
  Keep each post's text in `sessions/<date>/posts/` and append the posted URL to the file.
- **Upstream issue #21** (viejunerd/Eglantine-PS5-) is 100+ comments of history: delegate a full read to a
  subagent.

## 8. Other folders under `~/Desktop/work`

| Folder | What it is |
|---|---|
| `gbb-tools/` | Our tools: `eglog/` (STK), `steer/`, `pack-gbb.py` |
| `EglantinePS5/` | Clone of mucahidkambur/EglantinePS5 (the PS5 port), for reference |
| `Eglantine/`, `Lichii/` | Reference clones of Eden forks: `Eglantine/` is zortos293/Lichii, `Lichii/` is Djihads80/Eglantine (the names are swapped; check `git remote -v`) |
| `eglantine-runs/` | The group's older runs repo (eglantine-ps5-oot/runs), from before GHB |
| `saves/` | Save backups |
| `eglantineps5-explained.html` | An explainer page |

## 8a. The inventory (`inventory/`, added 15 Nov)

A full account of everything the three of us hold, so that "does this already exist?" costs one command
instead of twenty minutes. It is the standing rule's own search step, made cheap enough to actually do.

| File | Job |
|---|---|
| `INDEX.md` | one page, **read whole** at session start |
| `ledger.tsv` | 3,106 rows, one per item. **Never read whole — grep it** |
| `QUERIES.md` | the canned commands |
| `SCHEMA.md` | the 14 columns and the granularity tiers |
| `corpus-census.csv` | one row per archived run: which evidence it carries |
| `switches-classified.csv` | all 807 switches, with subsystem, control membership and flags |
| `validate.sh` | structure and leak check over any ledger |
| `mkmap.py` | regenerates the picture from the ledger, so no number is hand-typed |

**The ledger is local only.** It names local paths and the private fork, so it is never pushed or posted.

The `ghb-inventory` skill keeps it in sync (`sync` for a delta, `full` to rebuild, `ask` to search it).
Run `sync` whenever the sources have moved; a confident answer from a stale ledger is the failure the
ledger exists to stop.

**Two things it found that change how the toolkit is used:**
- `memmap.py` reads `EDEN_MEM_CENSUS_POOL`, which 80 archived runs carry. `RADV_PS5_MEMORY` /
  `available_mib` is in 1,149. **79 runs carry both** — that overlap is the cross-check for any new
  memory reader. Vampinity's eleven packed control starts (16 Nov) all carry both as well, so the
  cross-check corpus is now 90 runs, eleven of them on the agreed control.
- Three readers already emit JSON (`eglog.py json`, `count_flashes.py --json`, `bright_scan.py --json`).
  `memmap.py`, `ht_split.py` and `frame_split.py` did not — **Vampinity added `--json` to all three on
  16 Nov**, on the branch `vampinity/readers-json`, which is not merged into `main` yet. Until it is
  merged, a scorer that shells out to them must either use the branch or parse their text.

## 8b. The build-tree backup (`~/Desktop/work/eps5-build-tree/`, added 16 Nov)

The build tree only ever existed inside the Docker container `eps5-build`: `/work2` is not a volume and
no `gbb-*` branch is pushed to any remote. Six branches had commits that existed nowhere else.

    docker exec eps5-build sh -lc 'cd /work2/Eglantine-PS5- && git bundle create /tmp/b.bundle --branches --tags'
    docker cp eps5-build:/tmp/b.bundle ~/Desktop/work/eps5-build-tree/eps5-local-branches-<date>.bundle
    docker exec eps5-build rm -f /tmp/b.bundle

**Verify by restoring, never by trusting the bundle:** `git clone --bare <bundle> /tmp/t` and check that
a known build's commit is there. The 16 Nov re-bundle restores 508 commits across 7 branches with
`gbb-t134` at `7ba630d`; `t134-gbb10` was built from `d4830fb`, one commit earlier.

**17 Nov: every container repo with local branches is bundled** and verified by restoring each one:
`Eglantine-PS5--2026-11-17.bundle` (511 commits, 6 gbb branches), `alpha-t186-2026-11-17.bundle` (480,
`alpha-t186-forceid` at `fdc75aa`, the alpha's rebuilt source), `t134-merge-2026-11-17.bundle` (38) and
`t134-core-trial-2026-11-17.bundle` (1). Not in any bundle: uncommitted work. That's only submodule pointers and
`.deps`, except in `t134-core-trial`, which has 355 uncommitted files (a superseded trial). Re-bundle the same way
after any new commit in the container.

It sits **outside** the package on purpose, so a session close never files it away. `captures/` beside
it holds the second copy of each capture video (runKW2's Kokiri walk, 14 Nov; runBC1's baseline start, 17 Nov),
with `SHA256SUMS` naming each original. Copy every new capture there the day it comes off the console.

**The symbols for the two live builds are out** (16 Nov): `eps5-build-tree/symbols/t134-gbb9-llvm-pie.elf`
and `t134-gbb10-llvm-pie.elf`, 210 MB each, `sha256` checked against the container copies. Copy a new
build's symbols out the same way, with `docker cp eps5-build:/work2/keep/<build>-llvm-pie.elf`, and
re-bundle the branches whenever a build is made.

**Superseded symbols deleted (23 Nov, disk full):** the 57 `*-llvm-pie.elf` of superseded builds in `/work2/keep`
(vt1, vt2, t83, t85, t120, t134-gbb1..8; 11 GB) are gone; rebuild a build to get its symbols back. `/work2/keep` now
holds the four live builds' symbols (t134-gbb9, t134-gbb10, a186-gbb1, a186-gbb2) plus the small patches and logs.
Also deleted: three stale `ps5-eden-headless.*` caches in `/root/.cache` (5-7 Nov; the 17 Nov one stays). **Copy
a new build's symbols out the day it is made:** a186-gbb1 and -gbb2 are in `eps5-build-tree/symbols/` too.
**The alpha's own symbols (4 Dec):** Vampinity's unstripped `T186-alpha-llvm-pie.elf` (draft release
`t186-alpha-symbols` on GHB, team only; zstd 66 MB, 211 MB unpacked) is in `eps5-build-tree/symbols/` (both checksums in
`T186-alpha-SHA256SUMS.txt`) and in the container's `/work2/keep/`. Its whole `.text` (0x2d8f380 bytes) is byte-identical
to the installed alpha's eboot code at eboot offset 0x176f0; eboot+X is X in the ELF. It reads the sampler's files
(`EDEN_SAMPLE_THREADS`, gap 3b) with the tree's `console/eglantine-tools/sample-report.py`. Local only; never pushed.
**The disk:** when it fills, Docker's engine crashes and hangs (23 Nov, 11:21); force-quit `com.docker.backend`
and start Docker again, then `docker start eps5-build`.

## 9. Gotchas that cost us time

- **zsh:** an `echo ===` line errors. Unquoted `$var` doesn't word-split, and unmatched globs error
  ("no matches found").
- **The shell's working directory resets** between commands. Use absolute paths.
- **"Does it already exist?"** We rebuilt a flash counter, a GPFIFO counter and a steer tool that already
  existed. Search `tools/`, `docs/` and `SWITCHES.md`, and grep the tree, first.
- **`available_mib` is the largest free block, not the total.** `headless/performance.cpp` says so in a
  comment. The `EDEN_POOL_LEDGER` line says "out of the pool", so free = pool − ledger. We read it the
  wrong way on 15 Nov and published a wrong conclusion twice before Vampinity caught it.
- **Instruments distort timing.** `EDEN_GBB_BACK_CALLS` +25% on the back, thread profiler +12%, submission
  stats about 2%. Counts survive, times don't.
- **Hand-played stops drift** (up to 12% at stop D). Use the script.
- **Stale files:** the console's `logs/` holds every earlier session's dumps. Match files by the pid in the
  run's own log, or use `EDEN_GBB_LOG_SESSION=1`.
- **Another session may be working in PKG at the same time.** Only add files you own, and don't rewrite
  shared ones without checking.

## Saves for the routes (`save-exports/`, since 17 Nov 2026)

The user keeps one folder per route in `PKG/save-exports/`: the save to import (`0400486024DEC000/account/`, which
goes into the console's `save-import/0400486024DEC000/account/` before Save data → Cross "Import") next to the route
script it belongs with. `baseline/` and `kokiri/` hold the same house save. `field-to-past-field/` holds Vampinity's
field save (his own save of 13 Nov, shared 17 Nov). Its newest entry is the field one, and slots 00, 04 and 05 are
in the field. Each script there is byte-identical to the run folders' `script.txt` (17 Nov: v6 `e68ac8b551b2`,
Kokiri `89c854dc2512`, field `c4fada64155f`). **Local only:** a save folder carries the profile id. The close
never files it, and nothing in it is ever packed or pushed.

## Changes of 17 Nov 2026

- **Routes.** Baseline **v9** (`gbb-tools/steer/baseline-door/build_v9.py`, sha1 `d6e6b8d4cf42`): v6 without the
  house door's timed camera swing; a door miss shows as `wait_skipped line=115` then `wait_timeout line=118`. Kokiri
  **v2** (`steer/kokiri-four-stops/build.py`, sha1 `d40196a1a1d0`): C re-centres every 10 s, D searches finer. Both
  are in `stk/windows.json` (with v8, kept to score BX1). **A LOOK cut from a PS5 capture doesn't work in dark
  scenes:** cut it from the app's own screenshot.
- **`eglog/stopring.py`** reads each run's stands from its own `script.txt` (pairs of `MAYBE 1 LOOK` lines), so any
  Kokiri version works.
- **`stk/pack_run.py`** has Vampinity's wrapper rules: profile ids by value (from `config.json` and save paths),
  the save path's middle as hex, private words checked from 3 characters, and pad lines dropped whole.
- **Quit timing:** Kokiri, wait ~15 s after the shop-sign stand; field, 4 minutes after the area past the field
  first shows; baseline, 70 s or more after the door opens. A run quit before `script_done` doesn't count.
- **Email:** commit only as `GrowingBlackBeans@users.noreply.github.com`. A web merge uses the account's email
  setting (private since 17 Nov). After any merge, check the merge commit's author email.

## Changes of 18 Nov 2026

- **The harness only sees the player's arrow in x 742-992, y 743-993 per mille** (`kRegion*`, `headless/minimap_steer.h`).
  A minimap that reaches higher up the screen can't be steered there: the arrow is invisible to a STEER, which then
  never moves. Outside the box the detector can also read **map icons as the player** (a fixed false position for
  20 s at the village's entrance). Before scripting any new area, measure the arrow's y in a capture (the red-pixel
  centre of the minimap) and start inside the box with a margin.
- **The mountain route is retired** (runLA1-LA4): its top half is above the box, so it had to replay recorded input
  blind, and a rolling obstacle threw the replay off the path. The later area is now **a village lap**, fully steered.
- **A short detour needs its own STEER leg with a small radius** (r=3): with r=6 a 5-per-mille detour round the
  gatehouse fence counted as reached from the wrong side (runLV1).
- **A route can end itself at the title screen:** village v2's tail opens the pause menu (Options, R1 until the
  System tab, Down 4, A, Up, A), each step gated by a picture check cut from a capture. Picture checks cut from
  captures work for HUD maps and menus; not for dark game scenes (baseline v8).
- **Recording:** `EDEN_TEST_RECORD=1` records nothing in a game opened by hand while `EDEN_TEST_BOOT` is set; leave
  `EDEN_TEST_BOOT` out of a recording env (runLR1 recorded nothing, runLR2 worked). A recording's clock is the app's,
  not the capture's: align them on two known presses (the Load press, the first step).
- **Making a save for a route:** use an env WITHOUT `EDEN_TEST_DISCARD_SAVE` (`save-make-LA/env.txt`), or the save
  goes to the discard copy and the export is unchanged. Check the export by comparing it with the previous one.
- **Captures:** ours (the PS5's own recorder) are 59.94 fps. Vampinity found his OBS capture capped at 20 fps with added
  contrast (fixed 18 Nov); a capture's frame rate belongs in the run record before flash counts are compared.
- **pack_run.py** (PR #15 review): his scrub runs before the pad lines are dropped, and the console numbers are learned
  across all of a run's files. The packed run keeps `script.txt` whole.

- **"Half" cache starts (20 Nov).** A build whose patch changes a hashed source file gets its own translation id, so
  the warm store isn't loaded: each start makes a new store from the restored driver cache (a186-gbb2:
  `prep_b7b2dd9e new`). The scorer classes these "half", and `stk_gate.py` has no floor key for them. Compare such
  starts against each other on the same build with `gbb-tools/eglog/abcompare.py` (4 a side, ABBA), as the 1211 cost
  test did (`sessions/2026-11-20/findings/1211-COST.md`). Check the build log's `src<id>` before claiming the store loads.

- **The gate exists:** `gbb-tools/stk/stk_gate.py` (`floors` from control starts, `check` a candidate), with the cold
  floor in `gbb-tools/stk/floors-cold-2026-11-18.json` (four eligible cold starts per route, all five scopes). It
  reads stable, picture, fast, smooth; noise floor = the control's spread; a number changes the verdict only with the
  permutation test behind it (else "watch"). Flashes and hitches print as "not measured" on the alpha. Write-up:
  GHB `docs/GrowingBlackBeans/cold-floor-and-gate-2026-11-18.md` (on the unpushed later-area branch).
- **Run folders sometimes come back with a `logs/` subfolder** (LV5, LV6): copy its files up flat before scoring, or
  the scorer misses `stderr.log` and reads the start as stopped early.

### 18 Nov, evening: the warm store and warm starts
- **The shared warm store** is `prep_5093ab9e` (runWS2), built by the shader set prepass on the alpha. The recipe
  (`user/cache/shader/0400486024dec000/oot-v131072-cache-v54.nx2recipe`) must be in place: setting the caches aside
  takes it too (runWS1 built nothing). A warm start logs `store prep_5093ab9e reused (80770 pipelines)`.
- **Warm starts restore the whole cache first** (`WARM-RUN-STEPS.md`, step 0): delete `/data/eglantineps5/user/cache`
  and `/data/eglantineps5/cache`, upload `warm-restore/`'s `user` and `cache` (27 files, 2.1 GB, the post-build copy,
  built and checked by `make-warm-restore.sh` from the USB copy against `runWS2/STORE-SHA256SUMS.txt`). Without it a
  warm start inherits every earlier play: the app's own pipeline files grow, and **the store itself grew** (80,770 →
  80,798) with no log line. N alone doesn't prove the state; the boot lines do: 80,770 reused, 80,770 known,
  `3 records read (3 own`, `Total Pipeline Count: 4`.
- **Warm floors** are built like the cold one (`stk_gate.py floors`); the key carries the store and N
  (`<route>|13.60|warm|prep_5093ab9e|80770`). Baseline and Kokiri done: `gbb-tools/stk/floors-warm-*-2026-11-18.json`.
- **If the console's `logs` folder isn't renamed before a start,** the app keeps the previous start's files beside the
  new ones (`*.prev.*`, an old `mkw-vma-<pid>-*.json`). Check the pid in `boot-trace.txt` and move the leftovers
  aside before scoring (runWB4, runWK2).
- **`mkw-vma-<pid>-900001.json`** files sometimes appear in a run's logs: the Vulkan memory allocator's dump (blocks,
  allocations, largest allocation). Not read by any tool yet.
- **The USB drive** holds the WS2 cache copy, the 7 capture videos and the 10-12 Nov builds (`usb-backup/`, checked
  with `SHA256SUMS-ALL.txt`). This app's shell can list the drive but not read its files; the user runs commands
  that read it.

## Changes of 19 Nov 2026

- **Warm floors for every scope** (`gbb-tools/stk/floors-warm-{baseline,kokiri,field,village}-*.json`). The baseline
  warm floor holds two boots on purpose (WB1: 36 own records) and must be rebuilt with
  `stk_gate.py floors … --allow-mixed-boot 'new-game-v9|13.60|warm|prep_5093ab9e|80770'`; any other warm floor with
  two boots is refused. Two days hold `runFC*` folders (12 and 17 Nov): the field cold floor is the 17 Nov ones.
- **The scorer (PR #23, #24, #20):** reads the warm boot (`pipelines_known`, `left_to_prepare`, `own_records`) and the
  gate checks it; four new numbers: `refused_pool_events`, `seconds_under_16_mib`, `stranded_at_low_mib` (stable) and
  `load_s` (smooth; 5 s resolution, routes with a load window). The after-the-load window now stops at script_done +
  10 s, like every whole-run number. The free block's minimum can't show memory getting worse past the field (it sits
  at 0-2 MiB): read the new numbers there.
- **`gbb-tools/eglog/walkbuilds.py`:** pipeline builds and GPU-thread build time per start and per walk window.
- **Field quit rule:** 6+ minutes after the screen goes black at the gate (a warm load is short; never count from when
  the area shows). Quitting late is free for the numbers (every window stops at `script_done`), but it costs console
  time: CL1B and CL1D ran about an hour past END. Quit within a few minutes of END. Early voids the start.
- **Crash at quit:** about 1 quit in 6 ends with the game's abort during shutdown; if the close doesn't finish
  (`end_kind: log_cut`) the start isn't a control. Quit method doesn't matter.
- **The store check is settled (19 Nov):** after runL1C's clean close the five small store files match `warm-restore/`, so a warm start leaves the store unchanged; step 0 still restores the other caches.
- **Nothing derived from the game's picture goes on GHB `main`** (Vampinity, 19 Nov): no capture frames, flash grids,
  minimap images. `build.py`'s `points.png` is gitignored. Removed files' copies: `archive/ghb-removed-2026-11-19/`.
- **Phase 4 run folders** (`runL1*`, `runLP1*`) are written from a warm field folder plus the arm's lines, with the
  changed lines listed in the header; a 2+-line arm is not control-eligible in stk, so read it as a screen against the
  control and compare arms with `abcompare.py`.

## Changes of 21 Nov 2026

- **"At the black" has one rule:** the last `RADV_PS5_MEMORY available_mib` before the script's `EDEN_TEST wait_met
  line=92`, in log order. Not the census (`EDEN_MEM_CENSUS largest=`): it prints only on triggers, so it can be ~100 s
  stale, and it runs on its own clock (~15 s behind). `memfree.py show RUN` prints it first ("at the black (t_s)"),
  and reads the newest `crash-*-stderr.log` holding the marker when stderr.log doesn't (crashed starts).
- **Logs folder:** if `logs` isn't renamed before a start, the app rotates the previous start's logs into `*.prev.*`.
  Check with `cmp` against the previous run's `stderr.log` before reading anything from them.
- **Quit soon after the script ends.** A start left running (S11, C3r: ~2 h) logs everything after `script_end`;
  count only up to `script_end` (the gate's windows already do).
- **After a reinstall** every start shows "crossed build yes, probes 3": harmless, the store is still reused.
- **A batch's table:** `sessions/2026-11-21/findings/M1A-S-gather.py` rebuilds a batch's per-start numbers (memfree
  + stk_gate keys) and the out-minus-in effect per unit from `M1-BATCH.md`.

## Changes of 22 Nov 2026

- **Counting refusals:** `EDEN_REFUSED_POOL` is throttled (32, then one per 5 s): never a count. Count stderr lines
  starting `EDEN_GRAPHICS_MEMORY an image was refused:` / `...a buffer was refused:` up to script_end (scorer 9,
  `graphics_refusals`). These are tries; report the distinct floor beside them (`sessions/2026-11-22/findings/retries.py`).
- **Crashed starts:** the app relaunches, so `eden_log.txt` and `stderr.log` are the relaunch's. Read
  `crash-*-eden_log.txt` and `crash-*-stderr.log`. Scorer 10 (PR #36) does, and is installed since 22 Nov.
- **Worst frame on the field route** is the save's own load. The load under test is `worst_after_black_ms` (scorer 10),
  reported and not gated: it is long-tailed (1.3-3.1 s across identical controls).
- **After a crash, close the app fully before step 0** (it re-creates `user/cache` as it closes), and look that both
  uploaded cache folders are there. Never accept the launcher's update: the control is 01.219.028.
- **Read a line's print site before counting it,** and tell a setting's echo from proof that it acted
  (`(floor 32` echoes; the reserve's block count acts).
- **Will a line change the shader store?** It does if its name is in `TranslationSwitches`
  (`vk_pipeline_prep.cpp`), plus `EDEN_UP_CANONICAL_KEYS` and the source-stamp line. Check every line added to a play env;
  an unknown name is silently ignored, so also check it is in the installed eboot (`strings -a`).
- **Batches:** `sessions/2026-11-22/findings/phase4/batch_kit.py` makes, checks and reads a batch's folders, and `start`
  checks one start's boot and which env really ran. It needs a frozen `BATCH-<b>-RULES.md` beside it.
- **Pressure drain is a parent:** without it, drain at area and load hold's drain step don't run (vk_rasterizer.cpp:3357, 3482).
- **Packing:** `pack_run.py` doesn't copy NOTE.md (copy it by hand), and a sparse worktree needs `git add --sparse`.
  Read the staged stat before committing. Run `sessions/2026-11-22/findings/scripts/audit.py <worktree>` after the commit.
- **Play:** env headers and NOTE.md get packed: write them without place names. The field save is the console's
  newest after a batch: import the play save first, export it after.

## Changes of 23 Nov 2026

- **The batch kit takes batches of any shape:** `ORDERS` (each batch's start order) and `MINC` (eligible controls a read
  needs) in `batch_kit.py`; batch `AS` is the drain at area split (12 starts, 7 controls to read). Batch A's read was
  checked unchanged after the edit. A filed batch can only be re-read from a folder holding all its runs.
- **The sitting check** for a two-sitting batch: `sessions/2026-11-23/findings/sitting_check.py` (each sitting's eligible
  controls against the other's, six numbers, two-sided permutation; p < 0.01 on any: every arm hold).
- **Step 0 check:** after the upload, look that `user/cache/shader/0400486024dec000/up_v1_2/prep_5093ab9e.bin` (~1.8 GB)
  is on the console. Without it the boot reads `store prep_5093ab9e new`, Total Pipeline Count 0, 0 records (C8, 23 Nov).
- **A `.prev.*` file isn't always the previous start's.** The app rotates whatever the last launch wrote, including a
  launch that sat in the launcher (`boot_skipped reason=not_armed`). Match it by pid and `cmp` before naming it.
- **A run folder may come back with a `logs/` subfolder:** move its files up flat, or the kit reads no stderr and reports
  "wrong settings ran".
- **Set-aside tries are packed under their own ids** (`--id runM1A-15-C8-try1`): copy the parent's env, script and
  declaration beside the try's logs, then pack.
- **Dossier figures:** every figure takes its colours and fonts from the page's tokens (no hard-coded colours, no
  separate dark copies). Scripts: `sessions/2026-11-23/findings/dossier/`.

## Changes of 24 Nov 2026

- **Batch B in the kit:** x (reserve floor out) is checked by its own line: a control, y and z show
  `EDEN_UP_JIT_LEND_UNDER_FLOOR mode 2: a code cache piece ... (floor 32)`, an x start the same line with `(floor 128)`
  (`ARM_MARK`). Each arm's best quiet verdict is capped (`CAP`: x "no change seen" only if its reserve-at-or-under-32
  counts don't overlap the controls'; y "no harm seen" at most), and per-arm counts are reported, not tested (`REPORT`:
  table refusals, DMA stripes, GPU bad_alloc, the census heap's live MiB at the black). Batch AS re-reads unchanged.
  The copy before: `batch_kit.before-b.py`.
- **A hung start** (no frames, no script_done, no crash file): close the app and copy its files, `eden_log.txt`
  included, into a `hang-try/` subfolder before anything else is launched. The next launch overwrites the main log and
  rotates only stderr, heap and boot trace to `.prev` (C7's first try in batch AS lost its main log that way), and
  `pack_run.py` won't pack a folder without `eden_log.txt`.
- **Packing in the sparse GHB clone:** `pack_run.py` needs `tools/` checked out (`git sparse-checkout add /tools/`).
- **A census recount at the black** (the allocator's largest piece at the last census line before line 92, means and
  ranks): `sessions/2026-11-24/findings/scripts/census_black.py <dir>`, written for batch AS.

## Changes of 25 Nov 2026

- **Automated starts: the runner.** Vampinity's runner (draft PR 38) at 31ace18, with `restore-save.py` from 634a2b0
  beside it (unused: no save is imported). A copy is in `automation/runner-31ace18/`; the setup is
  `automation/TODAY.md`. It runs on a Raspberry Pi joined to the PS5 by one cable, a network of its own (Pi
  <pi-address>, PS5 <console-address>, nothing forwarded). The Mac can't reach the console while the cable is set up. The console
  loads ftpsrv (:2121, writes env, script, test-quit and the cache) and websrv (:8080, launches the app, lists files).
  The user runs every command on the Pi; Claude never touches the console or the network.
- **A runner plan** is one JSON file with one entry per start, run in order: `python3 auto-run-wait.py PLAN` prints it
  and sends nothing; add `--go` to run it. **`--warm-copy ~/ghb-runs/warm-copies/ws2` is what restores the whole cache
  before every start.** Without it the start runs on whatever cache the console has, and it doesn't count (batch B's
  first runner start 1, 25 Nov). The copy was made once with `--make-warm-copy` and checked file for file against
  runWS2's 27 checksums.
- **What it does differently from the hand steps** (batch B's amendment 2): it doesn't rename the logs folder but follows
  the new process's files; it quits 10 s after `script_done` (about 5 min after the black on the field route); a hang
  stops the whole batch; it doesn't apply a batch's stop rule (the read does). It adds EDEN_TEST_BOOT and its own
  EDEN_TEST_SCRIPT to each env.
- **Play before a runner batch (30 Nov):** the runner sets the owner's caches aside and puts them back at the end,
  and env.txt likewise, so play caches and a play env don't reach a batch. Two things do: **it doesn't restore the
  save** (each start continues from the newest one, so re-import the field save from `save-exports/` after play), and
  **it keeps the app's menu file as it finds it** (a menu change made for play carries into the batch: diff the
  batch's `config-before.json` against the last batch's at import).
- **Its result folder** (`~/ghb-runs/logs/auto-<stamp>-<plan>/` on the Pi, copied into `automation/`) holds one
  `run<k>-<name>/` per start and the batch's own logs (`batch.log`, `warm.log`, `summary.md`). **It holds the console's
  address: it stays local** and is never packed as it is.
- **Batch B's tools** (`automation/batch-b/`): `make-plan.py PKG FIRST [LAST]` writes a plan from the batch's own folders
  (envs, route, 1200 s timeouts); `import-run.py PKG RESULT` copies each start's logs flat into its `runM1B-NN` folder,
  in the shape `batch_kit.py` reads. It refuses if the folder already has logs, or if the env or the route that ran
  differs from the folder's. Then `batch_kit.py start` checks each start, as for a hand start. For another batch, copy
  the two scripts and change the folder pattern.
- **Check a runner start for the restore first:** `warm.log` and `warm-note.json` in its result, and the boot reading
  80770 / 80770 / 3 own / count 4. A start without them is rerun at the end.
- **Packing a crashed play** (play7): when the relaunch overwrote the main log, stage the crash copies as
  `eden_log.txt`, `stderr.log` and `heap.log` in a scratch folder, add a NOTE.md that says so, and pack that folder.
  Leave out boot traces that can't be matched to the crashed process by pid.
- **The audit flags chat names** ("Vampinity", "waves") in packed env headers: write Vampinity and waveydude.

- **Batch L7 in the kit** (lane 7's re-opened lines): a proof regex may be `None` (the unit prints nothing; best quiet
  verdict "no harm seen") or start with `E:` (searched in `eden_log.txt`, not stderr: the IR free lines live there).
  `TPC_FREE` lets an arm's boot read a Total Pipeline Count other than 4 (preload out). Batch AS re-reads unchanged and
  batch B checks OK after the edit; the copy before is `batch_kit.before-l7.py`. Runner tools for it:
  `automation/batch-l7/` (`RUN.md`).
- **Batch C is ours** (Vampinity handed it over on 25 Nov: their drive is too full for cache copies). In the kit as
  batch `C` (four arms, three with no line of their own); `automation/batch-c/` adds the waits probe as start 29
  (`make-probe.py`), the plan (`make-plan.py`, 29 tests), the import, and `waits.py`, which decides batch D. Copy before
  the edit: `batch_kit.before-c.py`. Batch AS re-reads unchanged and B checks OK after it.
- **A runner result copied to the stick can come back empty** (batch B, 25 Nov: every file 0 bytes, the folders all
  there). Let the copy finish, eject, and check `du -sh` on the Mac before anything is imported.
- **The kit's `LAST:` regex** (25 Nov, evening): a REPORT entry starting `LAST:` gives a value (group 1 of the last
  stderr line that matches), not a count of lines. Batch C's "arenas given back" counted lines until then. Copy before:
  `batch_kit.before-arenas.py`; B reads unchanged.
- **Before a batch's read, rerun what doesn't count** (PR 48's review): an ineligible control (a log cut included) or a
  start without the restore goes into a small runner plan of its own, `--warm-copy`, before `read`. Batch B's C5 was
  missed this way.
- **Packing a batch:** `pack_run.py --alpha-env alpha-T186/PPSA98515/env.txt`, or `control_eligible` reads false in
  every run.json. Each NOTE.md carries its restore line (from the runner's result.json: time, size, seconds, files read
  back, the two digests; no address, no paths) and its VMA dump count. `automation/repack_common.py` does all three;
  `repack_b.py` and `repack_c.py` beside it are the patterns. Audit the gz logs too (`gzip -dc | grep`).
- **Filed batches:** the kit reads them by passing the folder as its third argument, e.g.
  `batch_kit.py read PKG C PKG/sessions/2026-11-25/runs <stk>`.
- **Pushes to GHB's `main` are refused by this app's safety check** (25 Nov, play7). Push a branch; the user merges
  it, or a PR is opened. "Packed runs go straight to main" (above) now means: through a branch.

## Changes of 27 Nov 2026
- **A runner start can run the wrong env.** In L7's second sitting (26 Nov, the morning after a freeze) all 23 starts
  took the env.txt that was in the app folder before the batch, not the runner's: the app runs from `/app0`, and it
  kept showing the old file. **Cause (the user, 27 Nov): the app folder was swapped to a186-gbb3 for runPlay8 and
  back between the sittings, and the PS5 kept running the original folder** (waveydude's heads-up, 25 Nov), whose
  env.txt the runner never wrote to. The signs: the boot's `script=` is `field-to-past-field.txt` instead of
  the runner's `auto-run-<name>.txt`, and the runner's note "env.txt lines the app did not report".
- **Guards since 27 Nov:** the runner (our copy, `automation/runner-31ace18/auto-run.py`) stops the batch at the
  first such start (`env_not_taken`); every batch's `import-run.py` refuses one. **Swap a build by replacing the files inside
  `PPSA98515/`, never by renaming or replacing the folder. Reboot the console after any build
  swap, freeze or crash restart.** (Corrected 27 Nov: `--new-boot` reboots nothing; it only clears the runner's
  note of an earlier stop or a may-hang test, so the next `--go` may start. Use it, or `--clear-stop`, only when the
  runner refuses for that reason.) Any runner note is read before a
  start is counted.
- **The FAST state (27 Nov, unexplained).** 14 starts of L7's redo (00:17-02:14) ran the field at ~81k ring words a
  frame and ~28 fps, against 124-154k and ~18 fps in every other runner start (110 of them); 7 missed the field gate.
  Env, build, caches, save, launch, clock and runner were the same; a reboot alone didn't bring it back (0 of 3).
  `automation/batch-l7/REDO-SPLIT-FINDING.md`. **Check:** `python3 -I automation/state-check.py <result folder>` (on the
  Pi: `state-check.py` with `eglog.py` beside it): FAST below 110k (median of the 5 s windows from 90 to 140 s).
- **Guards for it:** the runner stops at the first FAST start (`fast_state`; it needs `eglog.py` beside `auto-run.py`,
  else the first start refuses before anything moves; copy before: `auto-run.before-faststop.py`). L7's and CR's
  `import-run.py` refuse a FAST start and take an optional list of start names (`import-run.py PKG RESULT runM1L7-22-C10
  ...`; copies before: `import-run.before-faststate.py`). L6's import has it since 1 Dec (copy before: `automation/batch-l6/import-run.before-faststate.py`).
- **A control cut at the close counts** (L7 amendment 2, point 6; CR too; not A-C or L6 yet). Every runner log cut
  ends 16-20 s after script_done, during the shutdown (the watcher forces the exit 3 s after test-quit); the clean close
  only guarded the next start's caches, which the whole-cache restore replaces; cut copies of good controls score the
  same on every read figure (`sessions/2026-11-27/findings/CLOSE-CUTS.md`). The kit's `CUT_CLOSE_OK` (copy before:
  `batch_kit.before-cutclose.py`). The 25 Nov "rerun every log cut" rule above is replaced for these batches; the
  shared `stk_score.py` still reads such a control `control_eligible: false`, so the pack NOTE says why it counts.
- **One plan, several batches:** a night plan can hold entries from several frozen plans (`automation/night-2026-11-27/`);
  each batch's import takes only its own `runM1<batch>-` starts from the result.
- **Packing by date:** `automation/repack_cr.py` packs under its own date (`repack_common.pack` hard-codes 25 Nov).
- **Packing two batches at once (30 Nov):** `automation/repack_l4.py GHB STAGE` packs L4 (29 Nov) and L4B (30 Nov)
  under their own dates, writes each start's restore line from its `runner-result.json`, and handles a number the
  scorer couldn't give ("none (not measured)") and starts that never reached the walk (L4B's h). The GHB clone must
  have `tools/` checked out (the packer imports `tools/pack-run.py`); in a sparse clone, `git sparse-checkout add tools`
  and stage the runs with `git add --sparse`.
- **Batch L4S (30 Nov):** lane 4's singles, `automation/batch-l4s/` (`make-plan.py`, `import-run.py`, `RUN.md`, the
  plan), the kit's `L4S`, rules `BATCH-L4S-RULES.md`. A batch per night of 44 starts holds 8 single arms and 12 controls
  with no more than three arm starts in a row.
- **The runner's tests** need Python 3.12 (`python3.12 -I tests/test_cold_start.py`, 44 cases) and `eglog.py` beside it.

## Changes of 1 Dec 2026
- **The morning after a batch is three commands** (L4S, L7W, L4P, I1 each have them): `after.py PKG <result> STK`
  (copy checks, import, each start's check, the read, saved as `read-<B>.txt`; it stops at the first problem: a missing
  or empty file, a start without its restore, a FAST start, a menu file not L4's (29 Nov, the reference), a runner note until
  `--notes-read`), then the call per the rules, then the repack. L4S only: `automation/batch-l4s/singles.py` credits
  each mix group's moves to the singles that carry them.
- **Proofs from heap.log (`H:`).** heap.log is the app's stdout. The kit's proof regexes take `E:` (eden_log) and,
  since L7W amendment 1, `H:` (heap.log). heap.log echoes every env line it read as `EDEN_ENV NAME=value`, a proof
  for a unit with no line of its own (L4P's b).
- **Batches that ADD a line (I1).** The kit's `ADD` table: an arm is the control plus its lines, not minus; `make`
  writes them, `check` refuses a line already in the control, in the stamp set, or missing from the eboot, and the
  read says "quiet: no cost seen". `automation/batch-i1/instruments.py pairs|listwait|shape|passes RUN` reads each
  instrument; `heap_clock()` places heap.log (no times) on the app clock by fitting its `EDEN_VULKAN_FRAME` lines to
  the 5 s fps lines (good to about ±3 s).
- **New batches:** L7W (the JIT set's six lines alone, 36 starts, `automation/batch-l7w/`, rules sha1 01f5e7c8dbf5),
  I1 (three log-only instruments, 18, `automation/batch-i1/`), L4P (lane 4's six partner units alone, 36,
  `automation/batch-l4p/`, rules sha1 7d8ffc0a68fc, frozen 20:23 UTC), and the L6 + I1 night plan
  (`automation/night-l6-i1/`). Order on the console: L7W, L4P, then L6 + I1.
- **Packing:** `automation/repack_l4s.py GHB STAGE DATE` writes each start's NOTE.md from its logs. It reads each
  start's row from the run folder itself, not the staged copy: the "cut at the close" check needs
  `runner-warm-note.json`, which the stage leaves out (fixed 1 Dec; copy before: `repack_l4s.before-cutfix.py`).
- **Desk readers on logs already on disk** (`sessions/2026-12-01/findings/`): `pool_holders.py` (who holds the pool,
  101 controls), `swap_hitches.py` (the swapper against hitches), `guest_idle.py` (guest-core idle from
  `EDEN_PERF_IDLE`, which `EDEN_PERF_REPORT=1` in the control writes to heap.log every 5 s).
- **Before saying the build lacks something:** search every source root uncut, plus the eboot's strings (the per-pass
  GPU timer was missed on 1 Dec by reading only part of a hit list).
- **A gate miss is not a wrong env (L7W C3, 2 Dec).** A runner note `script_stopped EDEN_TEST wait_timeout line=92`
  with the start's own `script=` means the bridge push missed the gate: the start doesn't count for the six numbers,
  and if 10 or more controls remain the read goes on with `--notes-read --read-anyway`. Its NOTE.md is written by hand
  (`repack_l7w.py` has C3's as the pattern).
- **Clean-seed copies (DG).** `automation/batch-dg/make-clean-seed.py WS2 CS1` (run on the Pi in `runner-31ace18/`)
  derives a copy in warm_cache's own format: store files, prep_stores.txt, the recipe and launched.json kept;
  vulkan_*.bin, first_start.list, nup/ and every driver-cache file dropped; cache/radv empty. It refuses an existing
  target and any file it has no rule for. The kit's `SEED` table checks each start's boot (Total Pipeline Count 0, no
  driver cache loaded) and `BASE` checks lines added on both sides (DG's `EDEN_UP_FAULT_LOG=1`).

## Changes of 2 Dec 2026
- **A USB drive holding a `PPSA98515/` folder takes over the app.** When such a drive is in the console, ShadowMount
  mounts its copy as the app and ignores `/data/homebrew/PPSA98515` ("Duplicate PPSA98515 ignored … existing:
  /mnt/usb1/PPSA98515"). The app then reads the drive copy's env.txt from /app0. On 2 Dec that was a batch control env
  with `EDEN_TEST_DISCARD_SAVE=1`, so play saves went to the discard copy (30 Nov and 2 Dec plays), and L4P's start 1 ran
  the wrong env. **Keep no app folder on the stick, and keep the stick out of the console except to copy files.** To
  check a start: `grep 'nullfs mounted: .* -> /system_ex/app/PPSA98515' shadowmount-debug.log | tail -1`.
- **The runner checks it** (our copy, `automation/runner-31ace18/auto-run.py`): at start-up and before every `/launch`
  it stops with `app_elsewhere` if the app's newest mount isn't from `app.env_folders`. Copy before:
  `auto-run.before-mountcheck.py`.
- **After any play, check the env that was read:** heap.log echoes every line as `EDEN_ENV …`; a play log with
  `EDEN_ENV EDEN_TEST_` lines didn't run the play env.

## Changes of 3-4 Dec 2026
- **The runner gives each start its own cache copy and freeze limit** (`automation/runner-31ace18/auto-run.py`; tests
  48/48 with `python3.12 -I tests/test_cold_start.py`):
  - plan key `warm_copy`: a copy's folder name, beside `--warm-copy`'s. That start restores from it, and every copy
    is checked before anything moves. The plan print lists them.
  - `--freeze-wait S`: the batch's freeze limit (default 30; under 30 is refused).
  - plan key `freeze_wait`: one start's own limit, 30-600 s. The print says "OWN FREEZE RULES".
  - Mixed sittings work: DG's clean-seed controls (cs1, 90 s) and I1's warm starts (ws2, 30 s) are in
    `automation/rerun-dg-i1/`.
  - Backups: `auto-run.before-entrycopy.py`, `auto-run.before-freezewait.py`, `auto-run.before-perstart-freeze.py`.
  - Always print a plan through `auto-run-wait.py`: the core check only knows pad lines.
- **After a console restart, wait about 2 h before a batch.**
  - The first launches after a restart stop at the gate's wait (`wait_timeout line=92`, the same minimap frame). This
    lasted 45 min on 27 Nov and over 2 h on 3 Dec.
  - The app's process id in `boot-trace.txt` (`pid N`) shows how many launches the console has had since the restart.
  - `--new-boot` changes nothing on the console; it only clears the runner's record of the last stop.
  - The cause is open; the user will look into it. There is no automatic stop (the user's choice): watch the first
    start's runner note and stop by hand.
- **The kit** (`batch_kit.py`):
  - `extra PKG B O` makes only the folders an amendment added and leaves made ones untouched (DG starts 17-19).
  - `BASE` batches (lines on both sides) are scored against the alpha env plus those lines.
  - 9B is one block. DG's order is 19 starts.
- **The shader store's name** (lane 5 triage, `vk_pipeline_prep.cpp`):
  - The stamp hashes every set line of the generated `TranslationSwitches` list (352 names).
  - Taking out any listed line needs a new store, built by a prepass on a copy, then `--make-warm-copy` (about 2.2 h).
  - Copying ws2 under another name doesn't work.
  - SOURCE_STAMP mode leaves `TRANSCODE_WAIT` and `PRELOAD_ALL_PIPELINES` out of the name.
- **The clean seed (cs1) load can crash:** 3 of 12 DG controls crashed at about 350 s, with the largest free block
  at 9-22 MiB. Plan rerun controls for clean-seed batches.
- **The primer's print edition:** `python3 -I drafts/make_print.py drafts/emulation-primer.html
  drafts/emulation-primer-print.html`, then headless Chrome `--print-to-pdf` (`--no-pdf-header-footer`).

## Changes of 4-5 Dec 2026 (4 Dec night and 5 Dec)
- **The seventh number** (`batch_kit.py`): the median, over a start's windows after the black, of each window's worst
  frame. Tested only in batches whose frozen rules name it (RT, L5); in every other batch it's printed "reported, not
  tested", so no earlier call changes. False-move rate with identical controls 4.8% (six numbers alone: 4.2%). It exists
  because the six missed a stall that repeats every window (9B's n; C's z).
- **The runner** (`automation/runner-31ace18/`, tests 54/54 in `eps5-build`: copy to `/tmp/rt`, then
  `python3 tests/test_cold_start.py`; the Mac's python3 is 3.9). In GHB on Vampinity's runner-draft via #86 and #87,
  except the route stop:
  - plan key `save_copy: "<name>"`: after that test, the console's live caches are saved as a warm copy of that name
    beside `--warm-copy`'s, with a checksum list. A failed save ends the batch (`save_copy_failed`).
  - A test whose `warm_copy` names a copy beside `--warm-copy`'s needs `--warm-copy` given, even for a print-only run.
  - `warm_cache.MAC_SPARE` = 5 GiB: a save needs about the copy's size (~2.1-2.2 GB) plus 5 GiB free on the Pi.
  - plan key `fast_check: true`: the FAST state check reads only the tests that ask (it skips set-prepass starts). It
    needs eglog, found beside the runner or in GHB's `tools/GrowingBlackBeans/eglog`; a test that asks without it is
    refused. The plan print says "FAST STATE CHECK: N of M".
  - **Local only, not in any PR (the user's call):** `route_not_reached`. If the first two starts both end
    `script_stopped` at the same line before the first STEER/LSTICK/RSTICK, the batch stops (a wrong save, as in RT's
    void sitting 1). It is not the gate-miss stop the user declined on 4 Dec.
  - Backups beside it: `auto-run.before-setfast.py`, `-eglogpath`, `-fastoptin`, `-routestop`.
- **A saved copy carries its start's additions.** `shake-1` booted with 80,800 known and 1,212 own records, not ws2's
  80,770. Lane 5's proof start, not ws2, is each arm's baseline.
- **Lane 5's store build** (`automation/batch-l5/`, RUN.md): `make-recipe-seed.py` (only the recipe and launched.json),
  `make-build-plan.py PKG ARMS` (per arm: set start 1 from the seed, saved `l5-<a>-1`; set start 2, saved `l5-<a>`;
  a proof start on the field route), `proof.py PKG RESULT STK [--write]` (writes `phase4/L5-STORES.json`; refuses if
  it exists or the rules are frozen), then `make-plan.py PKG 1 24`. The set lines (`EDEN_UP_SHADER_SET*`) run the
  prepass before `EDEN_GUEST_START`. Pi space allows two arms a night: build-mp, then delete `l5-m-1` and `l5-p-1`,
  then build-r. `shakedown/` proved save and restore on the console (5 Dec).
- **Play logs from a later launch:** when the console was started again after a play, the play is in the `.prev` files
  (`eden_log.txt.old.txt`, `heap.prev.log`, `stderr.prev.log`, `boot-trace.prev.txt`). Pack those, renamed, with the
  STK's `pack_run.py` (play9).
- **Inventory map PNGs:** Quick Look crops to a square. Render with headless Chrome at the SVG's own size:
  `--headless=new --force-device-scale-factor=2 --window-size=1100,<height> --screenshot=...`.

## Changes of 6 Dec 2026
- **A store control for store-name batches** (lane 5's amendment 2). Arms that take out a store-name line run on stores
  built at the title (1 own record, Total Pipeline Count 1); ws2 was built in play (3, 4). So such a batch carries a
  store control: the control env unchanged on its own title-built store (L5's `s`, copy `l5-s`). Its store has ws2's
  name; its copy and counts tell it apart. The arms are called against it (`batch_kit.STORE_CONTROL`, `MINS`: at least
  6 of its starts; 4 v 4 can't reach p < 0.01). The kit's order check now compares mean places, controls included.
- **`make-build-plan.py PKG s`** builds the store control's plan (`build-s.json`).
- **`proof.py`** takes `--also FOLDER` (arms from a second build folder) and `--add` (with `--write`: add arms missing
  from `L5-STORES.json`, change none). For the store control it wants ws2's name and counts other than (3, 4).
- **`automation/batch-l5/freeze.py PKG [--go]`**: checks all three proved boots, the draft, and that nothing is made
  yet. With `--go` (on the user's OK): freezes the rules with a FROZEN line, makes them read-only, makes the 32
  folders, writes `l5-01-32.json`.
- **L5S, lane 5's split (7 Dec, `automation/batch-l5s/`):** each line of a moved mix alone on its own title-built
  store (copy `l5s-<key>`), against the store control s on `l5-s` (no rebuild). The Pi holds about 4 new copies
  (~2.1 GB each, 5 GB kept free), so stores are built and sat in pairs. `make-build-plan.py PKG KEY[,KEY]` →
  `build-<keys>.json`; `proof.py PKG FOLDER STK [--write]` (adds to `phase4/L5S-STORES.json`; checks the env is the
  control minus the one line); `freeze.py PKG L5S<n> [--go]` (freezes `BATCH-L5S-RULES.md` once for all sittings,
  makes the folders, writes `l5s<n>-01-NN.json`); `import-run.py`. The kit: `L5S_LINES`, `L5S_SITTINGS`
  (`RULES_FILE` maps a batch to its rules file). `batch-l5/after.py` routes L5S results to `batch-l5s/import-run.py`
  and notes (no longer stops on) the menu file's `library.recent`. STK for these tools: `gbb-tools/stk`.
- **Docked starts (9c, `automation/batch-9c/`):** the runner can't set docked; the user sets the console's video to
  docked 1x by hand before the plan and back to handheld before any handheld sitting. `make-d0-plan.py` →
  `d0-01-08.json` (8 controls); `d0-read.py PKG D0_RESULT STK [HANDHELD_RESULT]` reports store, crashes, room, guards,
  and log keys seen docked but in no handheld control.
- **A route stop in an arm is a result** (L5's rules): read like a crash ("changes what is on screen"), not rerun.
  The steering's arrow counts in stderr (`steer_timeout`, looks matched) show it without anyone watching.
- **a186-gbb4** (BUILDS.md): the alpha plus waveydude's refusal fit; it computes its own store id, so batch RF builds
  its own store first (`automation/batch-rf/`).

## Changes of 8 Dec 2026
- **Docked controls carry a declaration.** The kit's `CONSOLE`, `DOCKED` and `ECHO` (batch 9C): folders declared
  "base PS5, docked, 1x"; a start whose stderr lacks `Console mode: Docked` is void; every removed line's echo is
  checked both ways. The runner can't tell docked, so a docked sitting runs start 1 alone and checks it first
  (`automation/batch-9c/RUN.md`). `batch-l5/after.py --batch 9C` compares the menu file with D0's docked one.
- **a186-gbb5** (BUILDS.md, `a186-gbb5/README.md`): the alpha + measure-only instruments, store id forced to the
  alpha's (`EDEN_FORCE_TRANSLATION_ID`, gbb1's build line). A forced id is honest only when the id's inputs are
  unchanged: check `translation_inputs.txt`'s computed hash (`0f221957…` for the alpha's code) before trusting it.
  The patch series takes new core changes as numbered patches (`1310`), cut from saved originals.
- **Batch IN** (`phase4/BATCH-IN-RULES.draft.md`): gbb5's instruments against gbb5's own controls, after phase 4's runs,
  with a proof start first. Not frozen.
- **Design docs:** `drafts/architecture-review.html`, `drafts/architecture-register.md` (+ `.csv`),
  `drafts/candidate-sheets.md`, the shared dossier `drafts/dossier-2026-12-08-for-vampinity.html` (built by
  `drafts/dossier-0812/build.py`). Public copies: GHB `docs/GrowingBlackBeans/design-review-2026-12-08/` (PR #93).

- **A family split of a docked batch (9CF, `automation/batch-9cf/`):** the kit's `MARK2` takes a second proof line per
  arm (absent only in that arm); `ECHO` checks each family's lines both ways. **The kit's order check needs the controls
  at the arms' mean place too** (since 6 Dec): with 12 controls and runs of at most two arm starts, the only shape is a
  mirrored order that starts and ends on arm starts, two controls together at the middle. L7W's pattern no longer
  passes (9CF's first freeze was void on it).
- **Guest CPU per frame by stretch** (`sessions/2026-12-08/findings/9c-read/guestcpu.py 'GLOB'`): heap.log's
  `EDEN_GUEST_RUN` and `EDEN_PERF_IDLE` blocks have no timestamps; they're placed on eglog's 5 s windows by the fps
  sequence (eglog's own rule), then summed over the walk, all threads and by pool (main t86, pool A t146-156, pool B
  t157-162; LOGS.md's thread map). Each arm against the C starts, exact permutation. A one-off until it's ported to
  `eglog` with a test. The `Native zstd` counters are running totals: read them as differences.
- **Repacking a docked batch:** `automation/repack_dg_i1.py --batch 9C` (a `console` field in its batch table).

## Changes of 9 Dec 2026
- **guestcpu is in the STK** (`gbb-tools/eglog/guestcpu.py PKG GLOB [--control C]`, tests `tests/test_guestcpu.py`,
  LOGS.md): the 8 Dec one-off ported with the same rule and identical numbers on 9C. It searches `PKG/GLOB` and
  `PKG/sessions/*/runs/GLOB`, and adds **walk length** (`walk_s`) beside guest and idle ms a frame and the three pools.
  `automation/batch-9cf/RUN.md` points at it (the frozen 9CF rules still name the old path; same numbers).
- **Amending L5S's grouping** (`freeze.py PKG L5S2 --amendment 1 [--go]`): the flag reads
  `phase4/BATCH-L5S-AMENDMENT-1.draft.md` (one DRAFT line) and, on `--go`, writes `BATCH-L5S-AMENDMENT-1.md` read-only
  with a FROZEN line; the frozen record carries its sha1. The kit switches `L5S_SITTINGS` only while that file exists
  (or `L5S_A1=draft` for a dry run): S2 m3,m4,m5 (36 starts, `L5S_ORDER3`, arms a, b, d), then m6+r1, r2+r3, r4+r5.
  Singles, numbers, calls and minimums are unchanged. Without the flag, `freeze.py` freezes the frozen grouping.
- **One store alone** fits a 6 h console gap: `make-build-plan.py PKG m5` (three starts, ~4 h 25 m). Ctrl-C by the
  stop time; the runner never cuts a save in half. The Pi needs ~2.1 GB a copy and keeps 5 GiB free.
- **Repacking L5S:** `automation/repack_dg_i1.py GHB STAGE 2026-12-08 --batch L5S1` (arms a, b on their own stores,
  s on `l5-s`; the boot line comes from the kit's `store_boots`). Add an entry per sitting.

## Changes of 10 Dec 2026: the base check
- **`gbb-tools/stk/base_check.py`** (tests `stk/tests/test_base_check.py`, 8): is each start on the control's base
  (MEASURING.md §1a)? `python3 -I gbb-tools/stk/base_check.py RUN… --alpha-env alpha-T186/PPSA98515/env.txt [--arm
  LINE] [--json]`. Build from the boot trace's compile time (the alpha: `01.219.028 (Nov 14 2026 23:24:15)`; every
  T-build since prints the same version number), env from each run against the alpha's, the test's own lines from
  `declared.json` (`arm_lines`, `arm.lines_removed`/`lines_added`) or `--arm`, swap-ahead 2048 allowed on 13.x only.
  Exit 1 if any start is off base. Checked 10 Dec: L5S2's 36 starts all pass; Vampinity's 8d, pw9 and lane 6 starts
  (T191bsqW + v4.0d) and batch D's (T186 with the 13.x swap-ahead on 12.40; T186W, a 28 Nov build with the heap fix)
  all fail, each with its reasons.
- **Where it runs:**
  - `automation/batch-l5/after.py` runs it on every start of a batch right after the import, and stops if any is off
    base (backup `after.before-basecheck.py`).
  - **Reviews:** before approving any PR with runs meant for the roadmap (ours or anyone's), fetch its runs and run
    the check. Quote its last line in the review. "OFF BASE" means: ask for the base, or the result is labelled
    "on <build + env>" and can't close a roadmap item. No base check, no approval.
  - **Boards and roadmap:** every item that counts a result names its base. An item can't turn "done" from runs that
    fail the check (`drafts/roadmap.json`: the `base` field).
  - The `ghb-session` skill (open: check collaborators' new runs; close: the base line in the brief),
    `review-regroup-replan` (a result's base before its evidence) and `report-back` say the same.
