# Our builds (GrowingBlackBeans `gbb` series)

**How to make one** is in `TECHNICAL.md` §2.

Each build is a commit in the build container's tree (`/work2/Eglantine-PS5-`) and carries every patch of the
builds before it on the same base. The version is `contentVersion` in `sce_sys/param.json`; the console's
boot trace prints it.

**When you make a build:**
- add a row here;
- write `PKG/gbbN/README.md`;
- keep the symbols in `/work2/keep/`.

**Installed now: Vampinity's alpha `T186` (01.219.028), from 16 Nov** — the shared control, installed over our own line so that we can run control starts. The zip is `GreenHatBoy-alpha-T186.zip`, sha256 `04180f05…5a1c90b7`, release `alpha-t186`.

**`t134-gbb10` (01.219.926) was the last of ours to be installed** (15–16 Nov) and it was run twice, `runWP1` (crashed at the memory wall) and `runWP1b` (completed, and answered waveydude's W-23 probe). Its patch is **0937** (renumbered from 0936 on 16 Nov) and it is in the local bundle, not only in the container. `t134-gbb9` was installed before it.

**Reinstalling one of ours** means dragging its `PPSA98515` back over the alpha's and restoring our env; the alpha keeps saves and in-app menu settings on the console, not in the folder.

## a186-gbb4 (6 Dec 2026) — the alpha + waveydude's refusal fit, for batch RF

| build | version | what it is |
|---|---|---|
| a186-gbb4 | 01.219.930 | The pure alpha (no 1211, no 1290) plus waveydude's W-40 refusal fit v2 (PR #44), ported by function: `EDEN_UP_PACK_REFUSAL_FIT=1`, `EDEN_UP_PACK_SPARE_BLOCKS=<n>`, both off unless set (unset = the alpha's code). Store id **not forced**: it computes `0f221957…` (as a186-gbb2 did; any rebuild of the alpha here does), so the alpha's warm store won't load. Host test passes; not installed, not run. Folder `a186-gbb4/` (README), container `/work2/alpha-t186` branch `a186-gbb4` commit `2d7cd39`, bundled in `eps5-build-tree/alpha-t186-2026-12-06.bundle`, symbols in `eps5-build-tree/symbols/` |

## a186-gbb5 (8 Dec 2026) — the alpha + measure-only instruments, for phase 6's gaps

| build | version | what it is |
|---|---|---|
| a186-gbb5 | 01.219.931 | The pure alpha (`1215232`) + waveydude's flash counter 1211 + our 1310 and three port files: `EDEN_UP_MEM_MAP_EVERY_S=<s>` (VMA, its separate pools and the heap's pages by fill on a clock, maps for the first `EDEN_UP_MEM_MAP_EVERY_MAX`), `EDEN_UP_UPLOAD_BYTES=1` (buffer upload bytes every 5 s), `EDEN_UP_GPU_THREAD_CPU=1` (the front's, back's and VulkanWorker's own CPU time), VulkanWorker in the sampler. All off unless set; all measure only. Store id **forced to the alpha's**; the inputs' own hash is the alpha code's (`0f221957…`), so ws2 loads honestly. Built, not installed: not before phase 4's runs are done. Folder `a186-gbb5/` (README), container branch `a186-gbb5` commit `8bbce5f`, bundled in `eps5-build-tree/alpha-t186-2026-12-08.bundle`, symbols in `eps5-build-tree/symbols/` |

## a186-gbb3 (25 Nov 2026) — the alpha + waveydude's depth recheck, for play

| build | version | what it is |
|---|---|---|
| a186-gbb3 | 01.219.929 | a186-gbb2's code plus waveydude's depth recheck (1290, his PR 34 patch, unchanged): `EDEN_UP_DEPTH_FEEDBACK_RECHECK=1` (off unless set). Store id **forced to the alpha's** (`7f977390…`) so the warm store loads: play only, never shared, never pooled with control rows. Built for runPlay8; not yet run on the console. Folder `a186-gbb3/` (README), container `/work2/alpha-t186` branch `alpha-t186-play` commit `228171e`, bundled in `eps5-build-tree/alpha-t186-2026-11-25.bundle`, symbols in `eps5-build-tree/symbols/` |

## a186-gbb2 (20 Nov 2026) — the alpha + waveydude's flash counter (1211)

| build | version | what it is |
|---|---|---|
| a186-gbb2 | 01.219.928 | The alpha's own code (tree `b61e7cd9…`) plus waveydude's patch 1211 from GHB PR #29, unchanged: `EDEN_UP_FLASH_COUNT=1` turns on the shown-frame flash counter (off by default). No forced id; its translation id is its own (`0f221957…`, not the release's: corrected 20 Nov), so the warm store doesn't load and each start makes a new store. Host test passed; on the console from 20 Nov (`run1211-*`). Folder `sessions/2026-11-21/builds/a186-gbb2/` (README; filed 21 Nov), container `/work2/alpha-t186` branch `alpha-t186-flash1211` commit `9c09976`, bundled in `eps5-build-tree/alpha-t186-2026-11-20.bundle`, symbols in `eps5-build-tree/symbols/`. First job: its cost, on against off, 4 a side |

## a186-gbb1 (17 Nov 2026) — the alpha with a forced translation id, parked

| build | version | what it is |
|---|---|---|
| a186-gbb1 | 01.219.927 | The alpha's own code (GHB `source/` chain, tree `b61e7cd9…` verified) with one build-system line: `headless/vulkan.cmake` passes `--test-force-id` when `$EDEN_FORCE_TRANSLATION_ID` is set. Built with waveydude's store id `116270f1…` so his `prep_8ba969cb` (81k pipelines) would load. **Parked the same night:** the warm arm moved to a store prepared on the release eboot, which needs no forced id. Never shared — the generator calls a forced id TEST ONLY. Folder `a186-gbb1/`, symbols in `eps5-build-tree/symbols/`, source in the container at `/work2/alpha-t186` (`alpha-t186-forceid`, `fdc75aa`), never pushed |

## On T134 (branch `gbb-t134`, base: Vampinity's T134)

| Build | Version | Commit | What it added | Status |
|---|---|---|---|---|
| t134-gbb1 | 01.219.917 | `a77525f` | Rebase of our series onto T134 by 3-way merge. 0916 parked (T134's 0578 covers it), 0927 parked | Superseded |
| t134-gbb2 | 01.219.918 | `0b1f39b`, `9f1721f` | waveydude's 0927 two-frame guard (`EDEN_UP_AHEAD_TWO`, `EDEN_UP_AHEAD_GUARD_SLOTS=2`), hand-merged with T134's 0569 | Superseded. The guard was adopted into everyday |
| t134-gbb3 | 01.219.919 | `8d7e3b8` | 0929 `EDEN_GBB_READ_SYNC_PENDING`; our log writers delete other sessions' files | Superseded. Read sync line closed 13 Nov |
| t134-gbb4 | 01.219.920 | `20a41e0` | 0930 `EDEN_GBB_READ_SYNC_CENSUS`, `EDEN_GBB_READ_SYNC_ONCE` | Superseded |
| t134-gbb5 | 01.219.921 | `795017a` | 0932 `EDEN_GBB_READ_SYNC_ESCAPE` (the escape dial) | Superseded |
| t134-gbb6 | 01.219.922 | `c1e8929` | 0933 `EDEN_GBB_READ_SYNC_REGIONS` (with an audit mode) | Superseded |
| t134-gbb7 | 01.219.923 | `023b565` | 0933's audit names its misses | Superseded |
| t134-gbb8 | 01.219.924 | `18aa687` | 0934 `EDEN_GBB_GPFIFO` (demand at the GPFIFO boundary; log only) | Superseded |
| t134-gbb9 | 01.219.925 | `3b94348` | 0935 `EDEN_GBB_LOG_SESSION` (one dump folder per session) | Superseded; installed until 16 Nov. Filed in `sessions/2026-11-13/builds/` |
| t134-gbb10 | 01.219.926 | `d4830fb` | 0937 (was 0936, renumbered 16 Nov) `EDEN_UP_AHEAD_GUARD_ORDER_PROBE` (waveydude's W-23 marker, ported from Vampinity's 1038 **+ its checker fix 1039**; needs `EDEN_UP_AHEAD_GUARD_SLOTS=2`) | Built 15 Nov, installed and run 16 Nov (`runWP1`, `runWP1b`). **Probe answered: 0 hits.** Superseded on the console by the alpha |

**Where they are:**
- Folders: gbb1-4 in `sessions/2026-11-12/builds/`; gbb5-8 in `sessions/2026-11-13/builds/`; gbb9 and gbb10 at the top of PKG.
- Notes: `gbb5/`, `gbb6/`, `gbb8/` are in `sessions/2026-11-13/builds/`, `gbb9/` (with `t134-gbb9/`) is in `sessions/2026-11-13/builds/`, and `gbb10/` is at the top. Their
  public copies are GHB `docs/GrowingBlackBeans/build-t134-gbb*.md` and `patches/GrowingBlackBeans/t134/`.
- Symbols: `/work2/keep/t134-gbbN-llvm-pie.elf`.

**Next planned:** nothing queued. Two asks are ports, not cherry-picks, each a build of its own:
waveydude's **W-24** resume probe (Vampinity's `1062`; `ahead_guard.h` does not apply on T134) and
**`EDEN_UP_LISTWAIT_STATS`** (his `1090` on T186; `gpu_split.cpp` does not apply). Of the Lichii T182
ports `0980-0990`, three of four spot-checked apply to T134 clean (`0983` does not), so a `t134-gbb11`
is possible without moving base — but a `t185-gbbN` on Vampinity's base gets all of them and his own
load-window work with them.

## On T120 (branch `gbb-t120`)

| Build | Version | What it added |
|---|---|---|
| t120-gbb1 | 01.219.908 | T120 plus our diagnostics 0901-0904, 0907, 0909, 0910, 0912, 0913, 0916, 0917 |
| t120-gbb2 | 01.219.909 | 0918 `EDEN_NX2_OVERWRITE_CHECK` audit |
| t120-gbb3 | 01.219.910 | 0919 `EDEN_GBB_GUARD_EARLY`, 0920 fence/readback audit |
| t120-gbb4 | 01.219.911 | 0921 `EDEN_GBB_BACK_CALLS` (back-thread breakdown, about +25% on the back) |
| t120-gbb5 | 01.219.912 | 0922 `EDEN_GBB_VITALS` and `EDEN_GBB_TIMELINE` |
| t120-gbb6 | 01.219.913 | 0923 `EDEN_GBB_FLIGHT` flight recorder, `EDEN_GBB_ENV` line, touchpad+R3 marker |
| t120-gbb7 | 01.219.914 | 0924 `EDEN_GBB_FRAMES_AHEAD2` (later parked) |
| t120-gbb8 | 01.219.915 | Port of waveydude's 0927; 0919 and 0924 parked |
| t120-gbb9 | 01.219.916 | 0928 flash counter `EDEN_GBB_FLASH` (later retracted as a flicker measure) |

All are superseded by T134. The folders are in `sessions/2026-11-11/builds/` (gbb1-7) and `sessions/2026-11-12/builds/` (gbb8-9).

## On T85 (branch `gbb-t85`)

The `t85-gbb5` … `t85-gbb11` folders (`sessions/2026-11-10/builds/`) are the 10-11 Nov builds, 01.219.901-907:
- the viejunerd v1.219.029 consolidation and 0913 `EDEN_GBB_SVC_PROFILE`;
- the copy guard 0914, the AMD fixes 0915, the Lichii #1199 port 0916, and 0917 `EDEN_GBB_COST`.

The folder-to-version match is by order in the branch log; these folders carry no `param.json` to confirm it.
All are superseded.

Older branches in the tree: `gbb-t83`, `gbb-vt2`, `gbb-ours21`, `ocarina-test-1/2`.

## Other people's builds we run as they are

- Vampinity's **T-builds** (`docs/Vampinity/BUILDS.md` in GHB is his list).
- waveydude's **W-builds** (e.g. `GreenHatBoy-W33-13.60-GBB-Tester.zip`, in `archive/collaborators/`).
