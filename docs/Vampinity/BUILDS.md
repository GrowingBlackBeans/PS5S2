# Builds (Vampinity's test builds)

Every test build, newest first: what it added, what it was built on and how it tested. Copied from the owner's
local build list on 12 Nov 2026 (10:45), with local paths and private details taken out. Nothing else is changed.
The rows T135 to T183 were added on 14 Nov 2026, shortened, from the same list and the build notes; their
test counts are scripted starts unless a row says the build was played by hand. The rows T184 to T187 were
added on 15 Nov 2026 the same way, and the rows T188 to T190 later that day; their counts are scripted starts
in handheld at 1x, except where the T186 row says played by hand.
T191 to T226 (15 Nov to 5 Dec 2026) are in the next section, in their own format; the table below covers T190 and earlier.

Names are `T<number>-<main change>`; the number kept counting from the old `ocarina-next` builds. Patch numbers
(four digits, for example `0586`) and switch names (`EDEN_...`) are written in full, so a search finds them.
Switches are listed one row each in [SWITCHES.md](SWITCHES.md). "Built on" is the base the build list names
("T133 + ...", "T19 plus ..."); `-` where it names none. Findings behind the newest verdicts are in [findings/](findings/).

## Builds T191 to T226, T191bsqWo and T191bsqWt (Vampinity's test builds, 15 Nov to 8 Dec 2026)

This section uses its own format: one short entry per build, oldest first within each line. The table further down
(newest first) covers T190 and earlier.

The engine source of these builds is held until the beta, so this page has no code, diffs or patch text. It gives
only what each build changes, whom it ports and what it did on the console. Every count comes from starts on a base
PS5 on firmware 12.40. Handheld or docked is given where the run notes name it.

Most switches are off unless set in env.txt, and the build then behaves as its base. Where a change has no switch,
or a switch is on by default, its line says so. "Keeps the store" means a player's built shader store carries over.
"Moves the store" means the store has to be rebuilt on the console, which takes hours.

Two lines branch from T191:
- **T192 to T226** carry ports and our own changes forward. None of them became a play build. T194, T203, T221,
  T221p and T226 move the store.
- **The T191b line** (T191b-credit, T191-hs, T191bW, T191bt, T191bsq, T191bsqW) keeps T191's store. Only changes
  proven in copy boots reach the play build. Vampinity's play build has been on this line since 1 Dec.

No build on this page has a public release; the public build is still alpha-t186 with play settings v4.0. T191bW was
offered to waveydude as a test build on 2 Dec (draft release with install steps). No result came back. No other build
here went to testers.

### T191 and the T192-T226 line

#### T191 (15 Nov, on T190)
- Lichii #1218 (Nanoc6, with PantACRO4life and zortos293) is now off unless `EDEN_UP_L1218=1`. It was on by default
  in T189 and T190.
- `EDEN_UP_L1731_CAN_EVICT=1`: Lichii #1731 part 1 (moonzzeyy).
- `EDEN_UP_TC_STALE_AGE=<frames>`: stale-image clean-up after an Eglantine commit by kraibse.
- `EDEN_UP_FB_SKIP_NO_MEMORY=1`: framebuffer guard after a commit by TheSkelly.
- Ours: a lock tag on every hang report, marker lines at image bursts, and a refused-image count.
- Keeps the store.
- Verdict:
  - First check passed on 16 Nov (3 control starts, a play-path start, store kept).
  - The play build from 16 Nov to 1 Dec: v4.0, then v4.0b from 19 Nov.

#### T192 (16 Nov, on T191)
- `EDEN_UP_JIT_GROUP_STATS=1`: one JIT count line every 10 s (log only).
- `EDEN_UP_JIT_FLUSH_EMPTY_TABLES=1`: after lethevimlet, part 1 of a JIT clear change.
- `EDEN_UP_JIT_TEST_CLEAR_S=<s>`: a forced full JIT clear, for tests (lethevimlet).
- Keeps the store.
- Verdict: not run on its own; it went to the console as part of T193.

#### T193 (16 Nov, on T192)
Twelve patches (about nine upstream items), each off unless set:
- Lichii #1939 (`EDEN_UP_L1939_DMACLEAR_RUNS`), #1911 (`EDEN_UP_L1911_AS_FREES`) and #1868 padded depth square
  (`EDEN_UP_L1868_PADDED_SQUARE`).
- Lichii #1906 (`EDEN_UP_L1906_DEFERRED_MAP`), #1897 (`EDEN_UP_L1897_TC_LANDING`) and #1903
  (`EDEN_UP_L1903_MAPPED_READ`).
- Eglantine's collector count, idle age and image reuse, by kraibse (`EDEN_UP_TC_GC_ITERATIONS`, `EDEN_UP_TC_IDLE_AGE`,
  `EDEN_UP_IMAGE_REUSE_MIB`).
- Ocarina2's ASTC opaque memo (`EDEN_UP_ASTC_OPAQUE_MEMO`).
- Keeps the store.
- Verdict:
  - Its entry gate stopped in 2 of 2 sittings on 16 Nov. One start in each had 20 hang-watch lines and a black screen
    of 40.6 and 43.4 s.
  - On 18 Nov, with nothing set, it matched T191 on hang-watch reports: 0 in 9 starts on each build. Soft signals
    against it: a longer time under 2 fps at the load (median 15.9 s against 9.5 s) and a longer black (35.6 s against
    32.5 s).
  - Its patches went on in T199.

#### T194 (16 Nov, on T193)
- oot-bc250's small-vector buffer list (no switch: always active).
- Lichii #1807/#1832 (`EDEN_UP_L1807_ROUTES`), #1853 (`EDEN_UP_L1853_TABLE_PRUNE`) and #863 points and lines as
  compute (`EDEN_UP_L863_MESH_POINTS`).
- The shader stamp exemption (`EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1`).
- **Moves the store.**
- Verdict: not run; its patches went into T203.

#### T195 (17 Nov, on T191)
Four ports, each off unless set:
- `EDEN_UP_L2052_REARM_WAKE=1` (Lichii #2052): a thread that waits again on a counter that already moved is woken at
  once.
- `EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1` (keep-pass; after an Eglantine commit by Tobim6).
- `EDEN_UP_L2054_RANGE_AGE=1` (Lichii #2054): a glued buffer no draw used in 60 frames is given back.
- `EDEN_UP_L1653_RADV_CACHE=1` (Lichii #1653): no separate pipeline file. The driver's own disk cache keeps the
  pipelines.
- Keeps the store.
- Verdict (17 Nov):
  - The entry gate stopped. All 3 starts reached the end of the script, but one had hang-watch lines (also seen on
    T191) and two had a memory wait out of range.
  - The arms batch ran 14 of 14 to the end.
  - Keep-pass, in its arms and an interleaved pair: about the same on screen in the field (17.6 to 18.2 fps), +3.2 fps
    standing after the load (13.8 to 17.0). Its costs: a longer black at the load in all 3 pairs, and a few more
    flashes while standing.

#### T196 (18 Nov, on T195)
- `EDEN_UP_W_HEAP_RESERVE_FIX=1`: waveydude's heap reserve fix. Each 32 MiB piece of the heap's spare is committed on
  its own.
- `RADV_PS5_BUDGET_FREE_PIECES=1`: the driver's memory budget counts every free 2 MiB piece (after
  mihawk-99/PS5_Mesa).
- Both off unless set. Keeps the store.
- Verdict (18 Nov, handheld, 16 starts, all ended normally):
  - Entry passed.
  - The heap fix filled its spare, but the case it is for never came up in these runs, so its benefit was untested
    here and no harm was shown. On T186 it had cut crashes on big area loads from 3 of 4 starts to 0 of 3. It went
    live later in T191bsqW.
  - The budget switch acted: 29-63 out-of-device-memory lines against 104-415 in the controls. Speed and load were
    unchanged.
  - Docked: 6 starts on T196 with T195's keep-pass and a park wait together gave 1 crash and 1 near-freeze.

#### T197M (18 Nov, on T196)
Four Lichii ports, each off unless set:
- #2051 (zortos293) `EDEN_UP_L2051_HANDLES`, against wall-trim colour flashes.
- #2163 `EDEN_UP_L2163_INLINE_INDEX`.
- the-cashman's lazy untrack, `EDEN_UP_L_LAZY_UNTRACK`.
- #2164 (tasarren) `EDEN_UP_L2164_SHARED_LAYOUTS`.

Also ours: a first microphone input (`EDEN_UP_MIC=1`). It uses waveydude's published ring layout and Porpoise's
run-time loading approach, with no code copied. Keeps the store.

Verdict (18 Nov night): 23 of 23 starts reached the end of the script, with 0 hang-watch lines and 0 crashes. Every
arm stayed inside the controls' fps band (14.0-14.6 median). Two caveats:
- The inline index fix never fired on this route.
- The mic test found the stream but could not reach the library; this was fixed in T198.

#### T198 (19 Nov, on T197M)
- Lichii #1329 (zortos293): one more term under `EDEN_UP_EXACT_EMPTY_SUBMITS`.
- `EDEN_UP_E909_PREPO_10500=1`: after an Eglantine commit by kraibse.
- `EDEN_UP_L1331_OWN_LINE=1` (Lichii #1331).
- `EDEN_UP_L1479_READ_SKIP=1/2` (Lichii #1479, the read half of stephenjayakar's change).
- No switch (always active): Lichii #2161 (dzervas) and #2100.
- The microphone library is looked for in more ways.
- Switches off unless set. Keeps the store.
- Verdict (handheld, v4.0):
  - The 19 Nov run was cut short.
  - The 20 Nov rerun ran 22 of 22 starts to the end of the script, with no crash and 0 lost waits. No arm showed a
    gain or a harm against 10 controls.
  - The "unimplemented 10500" line was gone in 3 of 3.
  - `READ_SKIP=1` skipped no reads on this route, so it was not judged. `=2` acted but gave no speed gain.

#### T199 (19 Nov, on T198)
- A test-script screenshot that finds no memory is dropped instead of ending the session. **This switch is on by
  default**; `EDEN_UP_SHOT_OOM_SKIP=0` turns it off.
- `EDEN_UP_E_SYNCPT_MIRROR=1`: Eglantine's syncpoint mirror.
- `EDEN_UP_L1977_IDLE_SUBMIT=1` (Lichii #1977).
- T193's twelve patches, carried over.
- `EDEN_UP_JIT_ONE_COMPILE`.
- Keeps the store.
- Verdict:
  - An entry and one arm ran on 19 Nov. Then 20 docked starts on T199 + v4.0b ran on 20 Nov, all clean, and no arm
    moved speed.
  - The single-compile JIT switch avoided about 58 MiB of duplicate compiles (JIT pool peak 416-432 MiB against
    464-496 MiB).

#### T200 (19 Nov, on T199)
- Four switches against a crash where a game thread's memory wait ends lost: `EDEN_UP_SIGNAL_STACK`,
  `EDEN_UP_LOST_STOP`, `EDEN_UP_LOST_KEEP` and `EDEN_UP_LOST_SPARE_MS`.
- All off unless set. Keeps the store.
- Verdict (19 Nov, on v4.0):
  - The keep reserve rescued 4 of 4 lost last tries, with no crash. Without it, all 5 starts with a lost last try
    crashed 1-4 s later (2 controls here, 3 on T199).
  - There is no crash-rate verdict: 0 of 9 against 2 of 10 could happen by chance about 1 time in 4.
  - Possible cost: heap give-ups at exit appeared only in keep starts.

#### T201 (19 Nov, on T200)
Three ports, each off unless set:
- `EDEN_UP_OOT_HEAP_TIDY=1`: after Fritchii, idea from Longshot PR #1478.
- `EDEN_UP_L1460_CLAIM_FIRST=1`: Lichii #1460 by atmanli and AmateurWizrd, PS5 port by heydemoura.
- `EDEN_UP_L2215_BACK_TRIMS=1`: Lichii #2215 by DuskDarf1.
- Keeps the store.
- Verdict (20 Nov, docked): the entry gate passed with three clean controls, and the arms ended clean.

#### T202 (19 Nov, on T201)
- `EDEN_UP_REACH_COUNT=1`: 29 places count whether the code a switch would change is reached on the route (log only).
- Off unless set. Keeps the store.
- Verdict: one out-of-memory crash in a docked control start (run2168), counted in the docked control tally.

#### T203 (20 Nov, on T202)
- T194's changes, renumbered.
- Two batches of ports, every new switch off unless set.
- **Moves the store on purpose.**
- Verdict:
  - The first store build on 20 Nov was started without the two settings the whole-game pass needs, so that pass never
    ran.
  - On 22 Nov the pass hit its time limit with the store partial.
  - A second pass on 23 Nov completed it (78,757 records).

#### T204 (20 Nov, on T203)
- The microphone through a link-time import (after waveydude's W-32/W-33).
- Off unless `EDEN_UP_MIC=1`, but every start now needs the system's audio input library.
- Keeps T203's store.
- Verdict (21 Nov):
  - 4 starts started and played like T203. The audio input import loaded in 3 of 3.
  - One new "Direct allocation failed" line came up once in each of three starts (no cause claimed).
  - The game never turned its microphone on.

#### T205 (20 Nov, on T204)
- `EDEN_UP_L2266_ROUND_BITS=1`: Lichii #2266 by danieljesus, rounding modes in the x64 FRINT fallback.
- Off unless set. Keeps the store.
- Verdict (21 Nov): 5 starts played like T204. The switch took but made no difference, so it is parked.

#### T206 (20 Nov, on T205)
- `EDEN_UP_QUAD_LUT_RETIRE=1`: after niakw/Prospero.Eden-Encore-vendor, from Lichii #414.
- A humming feed for the microphone (`EDEN_UP_MIC_HUM_FEED=1`).
- Both off unless set. Keeps the store.
- Verdict (21 Nov):
  - 6 starts played like T205.
  - The quad switch never acted on the route (the game drew no quads).
  - The humming feed was not judged by the scripted starts. A later hand test on T210 still got silence.

#### T207 (20 Nov, on T206)
- `EDEN_UP_RT_STANDIN_HOLD=<ms>`: holds the last frame while a render target has no memory.
- `EDEN_UP_RADV_MESH_SKIP=1`: a driver change after BXYMartin's work (heydemoura/PS5_Longshot PR 49).
- Both off unless set. Keeps the store.
- Verdict: not run; T208 carries its changes.

#### T208 (21 Nov, on T207)
- `EDEN_UP_FLASH_COUNT=1`: waveydude's shown-frame flash counter (GreenHatBoy PR 29), unchanged.
- Count lines for older switches.
- `EDEN_UP_REFUSAL_KINDS=1` and `EDEN_UP_PACK_REFUSAL_STAMP=1`.
- All off unless set. Keeps the store.
- Verdict (23 Nov, 19 starts, store kept):
  - The flash counter works at no speed cost. It caught 2 of 2 whole-screen flashes seen in the video.
  - One crash, in a plain control start.
  - Indoors, the switch arms were faster than the two controls: a lead only.

#### T209 (22 Nov, on T208)
Five ports, each off unless set:
- `EDEN_UP_L2357_FEEDBACK_VIEWS` (Lichii PR 2357).
- `EDEN_UP_DESC_FRAME_GUARD` (after Fritchii).
- `EDEN_UP_LAZY_FONTS` (Eglantine PR 929, nowhere02).
- `EDEN_UP_L2414_UNSWIZZLE_BOUND` (Lichii #2414, azeselh).
- `EDEN_UP_L2360_SPARSE_SKIP` (Lichii #2360, mastorok).
- Keeps the store.
- Verdict:
  - Played by hand on 22 Nov.
  - 23 Nov night: with the feedback views switch, the town was faster in 4 of 4 starts (median about 13.2 to 16.9 fps)
    and the field about 17% faster.
  - It is a lead only, because of a flash-rule loss sign and two stalls at the same town spot.

#### T210 (22 Nov, on T209)
- A start-up microphone probe and port choice (`EDEN_UP_MIC_PROBE`, `EDEN_UP_MIC_PORT`).
- Off unless set. Keeps the store.
- Verdict (23 Nov hand test): all probe tries and game openings read silence while the console's own mic meter moved.
  The follow-up is in T211 and T212.

#### T211 (23 Nov, on T210)
- `EDEN_UP_DEPTH_FEEDBACK_RECHECK=1`: waveydude's depth feedback recheck, GreenHatBoy PR 34.
- `EDEN_UP_REFUSAL_PROBE=1`.
- Microphone renames and `EDEN_UP_MIC_KEEP_OPEN`.
- `EDEN_UP_TIDY_RATE_31M=1`.
- All off unless set. Keeps the store.
- Verdict (24 Nov, 25 starts, 0 crashes). Town fps medians:
  - 13.1 with neither;
  - 17.2 with T209's feedback views;
  - 17.8 with waveydude's recheck;
  - 17.6 with both (the recheck does nothing while feedback views is set).

  Both are leads until clips and a direct confirm:
  - Feedback views stalled at the town spot in 3 of 6 starts, with memory squeeze lines.
  - The recheck did not stall, but showed more raw flashes at the arrival.

#### T212 (23 Nov, on T211)
- The update check is off in this build. There is no switch, on purpose.
- `EDEN_UP_FAST_MEMCMP=1|2`: after mihawk's PS5_Lichii (Codeberg).
- No new imports. Keeps the store.
- T212a and T212b add microphone test packages.
- Verdict (23 Nov, quick test on T212b):
  - All 7 new imports in T212b resolved on firmware 12.40.
  - One microphone opening gave real samples, which is the basis for T213's `EDEN_UP_MIC_HQ`.

#### T213 (23 Nov, on T212b)
- `EDEN_UP_PACK_REFUSAL_FIT=1` and `EDEN_UP_PACK_SPARE_BLOCKS`: waveydude's W-40 refusal fit (GreenHatBoy PR 44),
  under his switch names.
- `EDEN_UP_MIC_HQ=1`.
- All off unless set. Keeps the store.
- Verdict: one plain start passed (25 Nov); no verdict yet.

#### T214 (24 Nov, on T213)
- `EDEN_JIT_LAZY_CACHE=1`: from heydemoura/EglantinePS5 PR #136.
- `EDEN_UP_H135_COMMIT_WAIT=1`: our own change after PR #135.
- The test hook `EDEN_SPARSE_COMMIT_TEST=<n>`.
- All off unless set. Keeps the store.
- Verdict: one plain start passed (25 Nov); no verdict yet.

#### T215 (24 Nov, on T214)
- waveydude's PR 44 v2 changes, under his existing switches.
- Keeps the store.
- Verdict: one plain start passed (25 Nov); no verdict yet.

#### T216 (24 Nov, on T215)
- `EDEN_SWAP=1` and `EDEN_CRAM_UNITS=1`: from heydemoura/EglantinePS5.
- Both off unless set. `EDEN_SWAP=1` writes to the SSD, capped per session and per day.
- Keeps the store.
- Verdict: one plain start passed (25 Nov); no verdict yet.

#### T217 (24 Nov, on T216)
- `EDEN_UP_SKIPDRAW_COUNT=1`: counts draws skipped for want of a pipeline (log only), after waveydude's
  rejected-shader report.
- Off unless set.
- Keeps the store against its own base. In a later probe on a copy of a T191 store, one record that translated
  differently reset the whole store. T221p's `EDEN_UP_PREP_DROP_MISMATCH` is the fix for that.
- Verdict:
  - Its crawl kit (25 Nov) had 1 crash or hang in 3 starts. All 3 stalled in the load and none reached the indoor test
    spot, so that kit gave no verdict.
  - The town shop stall hit it too: one start stalled for 72 s there (run2482).
  - waveydude's recheck (25-26 Nov gate): town about +31% (+28 to +37%), 12 of 12 starts clean, but 400 ms+ GPU
    submissions in 4 of 6 recheck starts. The control was T191, not T217 without the recheck, so the gain mixes build
    and switch.

#### T218 (26 Nov, on T217)
- `EDEN_UP_LOST_ROUNDS=<1-6>`: a backstop for an indoor crash.
- Off unless set. Keeps the store.
- Verdict: not run.

#### T219 (27 Nov, on T218)
Upstream ports, each off unless set:
- `EDEN_UP_L2608_NO_BASE_VIEW` (Lichii #2608).
- `EDEN_UP_QUERY_STABLE_SLOTS` (Lichii PR 2627).
- `EDEN_UP_FENCE_STOP_LOCKED` (Lichii #2609).
- `EDEN_UP_NVHOST_CTRL_EVENTS` (Lichii #2623 and #2624).
- Keeps the store.
- Verdict: not run.

#### T220 (27 Nov, on T219)
Each off unless set:
- `EDEN_UP_BIG_LIFE_LOG`.
- `EDEN_UP_COMPUTE_CBUF_GUARD` (after Lichii).
- `EDEN_UP_L2151_WRITE_LOG_CAP` (Lichii #2151).
- `EDEN_UP_ASTC_FUSED_BC` (after Djihads80's Eglantine work).
- `EDEN_UP_L2235_DESC_BOUNDS` (Lichii #2235).
- `EDEN_UP_POOL_LEDGER_FIX`.
- Lichii #2488 (no switch: always active).
- Keeps the store.
- Verdict: not run.

#### T221 (27 Nov, on T220)
The store-rebuild series, each off unless set:
- `EDEN_UP_R2P_MASKED` (Lichii #2577, Reiixan), expected to cut mesh compile stutter.
- `EDEN_UP_MESH_NO_VERTEX_INPUT` (Lichii #2012/#2022).
- Four translation guards:
  - `EDEN_UP_L2480_GUARD`;
  - `EDEN_UP_L2301_GUARD`, which has no effect in our tree;
  - `EDEN_UP_L1616_GUARD`;
  - `EDEN_UP_L1825_GUARD`.
- **Moves the store.**
- Verdict: not run as its own build.

#### T221p (28 Nov, on T221)
- `EDEN_UP_PREP_DROP_MISMATCH=1`: a store survives one record that translates differently.
- **Moves the store again** (a store of its own, built on the console 1-2 Dec).
- Verdicts:
  - Town shop stall with Lichii #1868 padded square: 0 of 3 against 3 of 3 without (3 Dec; same inputs up to the stall's
    start, see shop-stall-2026-12-03.md). Live in Vampinity's play since v4.0c (T191bsq), still in v4.0d (T191bsqW).
  - Fixed-view A/B (3 Dec): inconclusive, 0 of 3 against 0 of 3.
  - Far trees were drawn properly in 2 of 2 starts, where the T191 line shows flat pale silhouettes. Different settings
    files were used.
  - Field load (4 Dec): junk frames in 2 of 3 starts on T221p against 0 of 3 on T191bsq. Settings files differed, and
    this junk comes and goes on both lines.

#### T222 (27 Nov, on T220)
- `EDEN_UP_BIG_BUFFER_NO_JOIN` (Lichii #1534, JohnsGoated).
- `EDEN_UP_GPU_LATENCY_HOLD` (after an Eglantine commit).
- Both off unless set. Keeps the store.
- Verdict: not run.

#### T223 (28 Nov, on T222)
Each off unless set:
- `EDEN_UP_L1736_CLEAR_LIST` (Lichii #1736, zortos293).
- `EDEN_UP_L2619_FENCE_STOP_FIRST` (Lichii #2619, danieljesus).
- `EDEN_UP_L2312_SMALL_SUBMIT` (Lichii #2312, after Fritchii).
- Keeps the store.
- Verdict: not run.

#### T224 (paused)
Planned as T223 plus T221p's store guard plus waveydude's heap fix. Paused on 1 Dec; nothing was built.

#### T225 (1 Dec, on T221p; built 5 Dec)
- `EDEN_UP_TSC_CLOCK=1`: after heydemoura/PS5_Longshot PR #101. Keeps the store.
- `EDEN_UP_PRECHII_BG_TRANSLATE=1`: Prechii's background translation (BenjiLangQc). Moves the store when set.
- Both off unless set.
- 5 Dec: first built with the release source checks on. That build found and fixed some host-build drift and eight
  stale checks. Not installed on its own; T226 is built on it.

#### T226 (5 Dec, on T225)
Built with the source checks on. Three changes, each after someone else's work:
- Lichii d4acca9200 (zortos293): a dynarmic race fix. A thread that clears the CPU's code cache could leave a CPU core
  running a code page it had already changed. Now the clear bumps a counter, and the core reloads the page when the
  counter moves. No switch, always on.
- `EDEN_UP_L2797_LIST_COPY_BATCH=1`: Lichii #2797 (zortos293). A batch of command-list page copies takes one barrier
  pair instead of one per 4 KiB page. With `EDEN_UP_REACH_COUNT=1`, the count `list_copy_batch` shows how many pairs
  it saves on a route.
- `EDEN_UP_L1639_PARK_WAIT=2`: after an Eglantine commit by kraibse (its guest fence wait). On top of `=1` (Lichii
  #1639 by DuskDarf1, already in the line), the frames-ahead probe parks too, and one fence action is armed per fence. `=1` and
  unset work as before.
- Both switches are off unless set. None of the three changes moves the store, but T226's translation differs from
  T191's and T221p's, so it needs a store of its own (about four hours on the console).
- Checked upstream but not taken: Lichii #1265 (no perf-map work per JIT block). The PS5 build already leaves that
  call out.
- Verdict: built and checked on 5 Dec, not run on the console yet. First comes a night that builds its store on a test
  copy, then a night with all new switches unset as a control, `PARK_WAIT` unset against `=1` against `=2`, and
  `LIST_COPY_BATCH`.

### The T191b line (keeps T191's store)

#### T191b-credit (30 Nov, on T191)
- T212's update check off (no switch), so an upstream update can no longer replace the build.
- The About screen's credit line (no switch).
- Verdict: the play build from 1 Dec to 3 Dec, with v4.0b.

#### T191-hs (1 Dec, on T191)
- `EDEN_UP_HALF_BIG_DEPTH`: a half-size host image for the large shadow map.
- Counts around it.
- Off unless set.
- Verdict: not run yet.

#### T191bW (1 Dec, on T191b-credit)
- waveydude's heap reserve fix (`EDEN_UP_W_HEAP_RESERVE_FIX`).
- Verdict:
  - Offered to waveydude as a test build on 2 Dec; no result came back.
  - Not used as a play build; T191bsqW carries the same fix.

#### T191bt (2 Dec, on T191b-credit)
- `EDEN_UP_ASTC_DECODE_TIME=1`: CPU time of each ASTC decode (log only).
- Verdict (kit fldt, 3 starts):
  - The decode burst is not the main cause of the slow field load. It is about 1,040-1,095 decodes and about 0.4 s
    of CPU on the GPU thread.
  - Garbage frames at the field load in 2 of 3 starts, as on T191.

#### T191bsq (3 Dec, on T191b-credit)
- `EDEN_UP_L1868_PADDED_SQUARE=1`: Lichii #1868, a padded depth target is looked up as the square it is.
- A 10 s count line for it (log only).
- Off unless set. Keeps the store.
- Verdict: fixes the town shop stall, where walking in dropped to 0.3-2.9 fps and once crashed.
  - Copy boots: 2 of 2 kept the store, no shop stall, lowest 22.3 and 22.8 fps.
  - Play build with v4.0c (v4.0b plus that one line) from 3 Dec to 4 Dec.

#### T191bsqW (3 Dec, on T191bsq): the current play build, with v4.0d
- `EDEN_UP_W_HEAP_RESERVE_FIX=1`: waveydude's heap reserve fix.
- `EDEN_UP_AS_UNMAP_ROUNDUP=1`: Eden #4841, an unmapped GPU buffer frees its whole rounded-up size.
- `EDEN_UP_PS5_FAST_CLOCK=1`: host and driver time from the CPU's counter. The idea is from heydemoura/PS5_Longshot
  PR #101; the code is our own.
- All three are off unless set; v4.0d sets all three. Keeps the store.
- Verdicts:
  - Copy boots (3-4 Dec): 2 of 2 kept the store with all three switches on, no shop stall, lowest 21.3-22.1 fps.
    Play build since 4 Dec.
  - The unmap switch is set but not yet exercised: no unaligned unmap happened on the test route.
  - **Open: junk at the town load fade.**
    - After a long session on one boot, T191bsqW showed full-screen garbage at the town load fade in 5 of 9
      short-walk starts.
    - On a fresh boot (kit l6c-cross, 4-5 Dec, two sittings), T191bsq had 0 of 8 and T191bsqW 1 of 8 (run2582).
    - The kit l6e-buildage (both builds on a long-running console) will tell whether this is the build or the
      session.

#### T191bsqWo (7 Dec, on T191bsqW)
- `EDEN_UP_NUP_MODS=1`: the NUP app loads romfs mods (before, it ignored them).
- `EDEN_UP_AUDIO_51=1`: a native 5.1 audio port (before, the app opened only a stereo one).
- Both off unless set. The ideas come from Oberon 3.1.0; the code is our own. Keeps the store.
- Verdict: with both off it costs nothing.
  - Control gate (kit wogate, 8 Dec, run2653 and run2669), both switches off: 2 of 2 kept the store, no shop stall.
  - Not the play build; the mod and 5.1 tests come next.

#### T191bsqWt (8 Dec, on T191bsqW): a trace build, log only
- `EDEN_GBB_VITALS=1` and `EDEN_GBB_TIMELINE=1`: GrowingBlackBeans' vitals and frame timeline (his patch 0922), ported
  by hand onto T191bsqW.
- `EDEN_UP_BACK_COUNTS=1`: counts two kinds of repeated back-thread work: descriptor pushes that repeat the last one,
  and render passes begun again on the same framebuffer.
- All three are log only and off unless set. Not based on T191bsqWo (no mod or 5.1 switches in it).
- Keeps the store: the translation id stays `src7f9773...` (418 files).
- **The first try moved the store (package `79107a`, never install).** 0922's hook in `vk_pipeline_cache.cpp` feeds a
  file that is part of the translation id, so that build got a new id (`srcc3241...`) and would have rebuilt every
  shader. The hook was dropped, so the vitals' two shader fields read 0 in this build; the rebuild kept the id.
- Not the play build. It is for a trace kit (counters on the field walk); no results yet.

## Notes on two builds

**T120 is the public testers' build (11 Nov 2026).** Published on Vampinity's word: branch `ocarina-dev-t120` (e40829e, the scrubbed tree) on github.com/Vampinity/Eglantine-PS5-, pre-release "Ocarina dev build T120 (for testers)", tag `ocarina-dev-t120`, asset `EglantinePS5-Ocarina-dev-T120.zip` (the checked stage + README-T120.md), a comment on issue 21. Nothing else is pushed or published for T120 or T116.

**T123 is HELD (11 Nov 07:14): do not install.** waveydude reported on issue 21 that his T120 + Build O branch crashed on his console two minutes after loading (std::bad_alloc on GPUBack in the texture cache's image join, a request of exactly 2 TiB: corrupted bookkeeping) and asked to hold off on `ocarina-t120-build-o`. T122 (452f177, package `ocarina-local-88054da-db167a`) is the build with his gate as we ported it (0554) and his NIR guard; the working repo's head is still the T123 commit 2d2ee9c, so a next build must start from 452f177's patch set or from his fixed branch.

## All builds

| Build | Commit or old name | Built on | What it added | Test verdict |
|---|---|---|---|---|
| T190 | 3f3ed4c | T189 | T189 + a log patch and a fix candidate for the crash in the load, both off unless set, both keep the store: 1250 and front lines under the existing `EDEN_UP_FAULT_LOG=1` (log only: each thread that waits over 250 ms for a moved-out page of game memory is named, waits are counted per thread every 10 s, and download landings over 50 ms of the thread that finishes the graphics side's downloads are counted), 1251 `EDEN_UP_BC_DOWNLOAD_UNLOCKED=1` (that thread brings a download's target pages in before it takes the buffer cache lock, so a wait for memory no longer holds the lock the GPU threads need; the landing itself still runs under the lock). | Built and checked 15 Nov 14:34 (same translation id, store kept). First on the console 15 Nov 18:20. With its new switches unset: one start through the load from the field, one the known out-of-memory crash at that load. `EDEN_UP_BC_DOWNLOAD_UNLOCKED` itself not run yet. |
| T189 | 899578c | T188 | T188 + 1240, a port of Lichii #1218 by Nanoc6 (with PantACRO4life and zortos293): the GPU memory registry's listeners run after its locks, in order (a fix for hangs at warps). **On by default**; `EDEN_UP_L1218_OFF=1` brings back the old path. Expected gain about 0 fps on our build. Front: a launcher guard that refuses a second, different game in the same app session when a per-game settings file is involved (log line `EDEN_ONE_TITLE`). Keeps the store. | Built and checked 15 Nov 09:58 (same translation id). Not on the console yet. |
| T188 | 7354f7a | T187 | T187 + eight upstream pieces, each behind its own switch, all off unless set, all keep the store: 1221 `EDEN_UP_L1816_RELEASE=1` (Lichii #1816 by moonzzeyy: finished decode images and device-local staging freed sooner), 1222 `EDEN_UP_L1795_LIMITS=1` (Lichii #1795 by zortos293, from jpkto's work: higher early read-back limits; acts only with `EDEN_UP_L1028_ASYNC_READBACK=1` and `EDEN_UP_L1028_EARLY=1`), 1223 `EDEN_UP_BC_DELETE_FRAMES=<1-7>` (lethevimlet's oot-bc250 mem-v13: deleted buffers freed sooner), 1225 `EDEN_UP_SWIZZLE_CHUNKS=1` (Djihads80's 16-byte swizzle runs from Eglantine b54d1f0), 1226 `EDEN_UP_L1789_WRITE_FILTER=1` (heydemoura's PS5 form of Lichii #1789 by cerroverb: write traps skip the texture lock; must be on at boot), 1227 `EDEN_UP_L1810_EQUAL_ACQUIRE=1` (Lichii #1810 by the-cashman; needs `EDEN_UP_L949_ACQUIRE=1`), 1229 `EDEN_UP_L1783_SPAN=1` (Lichii #1783 by zortos293 with #1794 by RomainROCH: a memory span checks every page), 1230 `EDEN_UP_TC_KEEP_GPU_FRAMES=<frames>` (lethevimlet's oot-bc250: recent GPU-written images kept, not while memory is short). 1220 gives the live ones a live switch id. | Installed 15 Nov (morning). (1) All new switches unset, CB: 2 of 2 through the load from the field, store reused. (2) `EDEN_GBB_PS5_PRIO=1` probe: the priorities take on 12.40 (asked 636, got 636), 1 of 1 through. (3) The 12 new lines of T187 and T188 plus `EDEN_UP_L1639_PARK_WAIT=1`, all on (AN), against CB with the hitch trace, alternating: CB 3 of 3 through, AN 1 of 3. AN1 crashed 31 s into the load, the largest free block at 0 and a game thread waiting 10 s for a moved-out page while the hang watch shows the downloading thread holding the buffer cache lock: the same kind as the three hand crashes on T186. AN3 ended during the title movie with no crash file. Cut after 6 of 8 starts. With its switches unset, 5 of 5 through in tests 1 and 3. AN2 walked at 21.3 fps against 18.1 to 18.4 and had far fewer long frames after the load (one start, a hint). (4) Plant test, 4 starts at one spot in the field: with `EDEN_NX2_NULL_SLOTS=2` the far rows of trees stay drawn while standing (2 of 2, never in the 2 controls), but flat and sky blue; grass and fps (about 18.6) unchanged; the scripted presses never made Link swing, so the swing part is void. |
| T187 | 3a55f8a | T186 | T186 + a staging cap and texture collector fixes, all off by default, all keep the shader store: 1190 `EDEN_UP_STAGING_CAP_MIB=<MiB>` with `EDEN_UP_STAGING_CAP_WAIT_MS` (past that much upload staging, a new upload waits a bounded time for a held buffer the GPU is finishing; idea from lethevimlet/oot-bc250 3794d4f and a7d5d65), 1191 `EDEN_UP_TC_COLLECT_FIXES=1` (the texture collector's old-image pass goes emptiest blocks first and its counts follow deletes; from moonzzeyy's Lichii #1731); and 1210 to 1214, ports of the testers' published patches, off by default. | Built and checked 15 Nov (same translation id). Never installed on its own: its changes are in T188, and six of its switches ran in T188's third test (see T188). |
| T186 | a75e5ff | T185 | T185 + four switches, all off by default, all keep the store: 1090 `EDEN_UP_LISTWAIT_STATS=1` (counters: how long the command reader waits for command lists the chip writes itself, and the reader's and the recording thread's clocks), 1091 `EDEN_UP_LIST_PARK=1` (test switch, not run), 1100 `EDEN_UP_DRAIN_ON_GROWTH=1` (the pressure drain runs once the allocator has grown 256 MiB since the last one; needs `EDEN_UP_PRESSURE_DRAIN=1`), 1101 `EDEN_UP_BIG_UPLOAD_CHUNK_RELEASE=1` (a big chunked image upload gives each staging chunk back once its copy is done). | Installed 15 Nov 02:29. First three tests, frame ahead off, one batch each: (1) candidate CB with the new switches unset: 2 of 2 through the load from the field, boot lines and speed as on T185; one of the two had a 3.4 s memory wait of the JIT's code cache at the load and a picture that stood still for 2 s after the black, which no unsqueezed CB start on T185 had (0 of 7), so one more pair is due. (2) The counters: in the area after the field the command reader waits on the graphics chip about 18 ms a frame, nearly all of it one wait on a grid list (macro 0xe74); about 12.5 ms on the field walk (two starts). (3) Under a 512 MiB squeeze: `EDEN_UP_DRAIN_ON_GROWTH` 2 of 2 through with the speed back in both (control 2 of 2, speed back in 1); `EDEN_UP_BIG_UPLOAD_CHUNK_RELEASE` never acted (0 given back), so it is not tested yet. Later on 15 Nov: (4) `EDEN_UP_DRAIN_TO_POOL=1` under the 512 MiB squeeze 2 of 2 through, control 1 of 2, but the shorter crawl of 14 Nov did not repeat (12.3 and 32.9 s under 1 fps, the control that got through 28.4 s). (5) Docked, frame ahead off: 2 of 2 through the load from the field, then 44 to 55 s black and 29 to 47 s under 1 fps, one 13.6 s stop of the picture. (6) Played by hand with play settings v4.0, handheld, 1x: about 2 hours in two sittings, 3 crashes (twice at the load from the field, after about 20 and 55 minutes of play; once indoors in the area after the field, 327 s after a fresh app start), each with 0 to 1 MiB as the largest free block; one stretch of about 34 minutes with two in-game reloads ended with a normal quit. (7) The alpha build, with play settings v4.0 (release `alpha-t186`): 2 of 2 scripted fresh-install first starts of the alpha's app (a test save on the console) reached the village. Source: [`source/T186`](../../source/T186/). |
| T185 | b6a584a | T184 | T184 + three changes for the load from the field, all off by default, all keep the store: front `EDEN_UP_GPU_READ_THROUGH_LOADS=1` (read-through only inside a load window; values `_MIB`, `_HOLD_MIB`, `_WAIT_MS`, `_CLOSE_S`), driver lead-mesh-46 `RADV_PS5_INTERNAL_RESERVE_MIB=<MiB>` (a reserve for the driver's own small buffers), 1070 `EDEN_UP_VK_OOM_RETRY=<tries>` (a refused descriptor pool is asked for again). | Installed 14 Nov 07:36. At the load from the field with frame ahead on: with the load window 4 of 4 through and the graphics thread never waited for memory (control 2 of 2, waited 3 and 5 times), but 9.0 to 10.9 fps from 45 to 70 s after the load began, against 14.3. With frame ahead off, arm CB (the window closing after 10 quiet seconds, plus the reserve and the retry): 6 of 6 through in two rounds, the graphics thread never waited, 13.8 to 14.1 fps from 45 to 70 s after the load began; the control without the window got through 0 of 2, 2 of 2 and 3 of 4 in three rounds, and its graphics thread waited for memory in 5 of the 6 starts of the last two rounds. In one CB start a game thread still waited 4.0 s inside the black. The reserve served once (256 KiB), the retry never ran. CB is play settings v4.0, a candidate that has not passed the gate yet. With CB: 2 of 2 new-game first starts reached the village. Under a 512 MiB squeeze CB crawls: 2 of 2 through but under 1 fps for 129 and 237 s after the load in one batch, 1 of 2 through in another; with `EDEN_UP_DRAIN_TO_POOL=1` 2 of 2 through in both batches. CB alone with 256 / 384 / 448 / 576 MiB taken away (one start each): through, crawls, crawls, crash. Frame ahead off against on: 0 and 0 ground flashes at the field edge against 187 and 191, 0 and 0 cloth blinks at the gate view in the next area against 117 and 138 a minute. Source: [`source/T185`](../../source/T185/). |
| T184 | 08710f7 | T183 | T183 + off-by-default ports: 1030 `EDEN_UP_JIT_REGALLOC_BITS=1` (Lichii #1517, Zortos with Liomar Oliveira), 1040 `EDEN_UP_JIT_X64_OPT=1` (Lichii #1531, Zortos with Julius Bairaktaris, from #717 by stephenjayakar and #641), 1041 (the two together), 1032/1033 `EDEN_UP_MESH_BEFORE_PASS=1` (ronaldpena007-ops, Lichii issue #1431), 1036 `EDEN_UP_PIPELINE_COUNT=1` (idea from lethevimlet's oot-bc250), 1038/1039 `EDEN_UP_AHEAD_GUARD_ORDER_PROBE=1` and 1062 `EDEN_UP_AHEAD_GUARD_RESUME_PROBE=1` (waveydude's W-23 and W-24 probes), 1055 + front `EDEN_UP_TEX_SHARE=1` (Lichii #823 by janvitos and #948 by danieljesus), 1060 `EDEN_UP_COMPUTE_WAIT_LOG=1` (the log line of Lichii #995 by Danny Ng), driver lead-mesh-45 `EDEN_UP_RADV_MESH_POINTS=1` (plant shadows; Lichii #863 by nemiward; needs `EDEN_NX2_MESH_POINTS=1`, which changes the store); 1034 always on (a log line that runs out of memory is dropped, not the app; Lichii #1475 by RomainROCH). | Installed 14 Nov 01:24, on the console until T185. At the load from the field: v3.9 + `EDEN_UP_WAIT_RECLAIM=1` 12 of 12 through in one round, but the graphics thread waited for memory in every start (longest wait 1.3 to 7.4 s) and no reclaim pass came in time for it; with read-through always on (`EDEN_UP_GPU_READ_THROUGH=2`) the graphics thread never waited (4 of 4), at 4 to 6 fps less in the area after the field; waveydude's pack in place (W-20) against v3.9, two starts each (run logs in `runs/Vampinity`): v3.9 got through 1 of 2. `EDEN_UP_GFX_SCALE_TIER` (T183): the game draws 1536x864, only 1.6 to 3.2 ms less graphics time a frame, and dark floor flashes at the gate view: kept out of play files. Of T184's own switches only the two probes ran (two starts). Source: [`source/T184`](../../source/T184/). |
| T183 | 008c6ef | T182 | T182 + five ports and one switch of our own, all off by default, all keep the shader store: 1000/1001 `EDEN_UP_AHEAD_GUARD_ALL_READS=1` (the frame-ahead guard's copies serve every GPU-side read; yuri2301's frame overlap reads, Eglantine c5145ace9), 1004-1006 `EDEN_UP_BACKX=1` and `EDEN_UP_BACKX_DRAW=1` (back micro-cuts of Lichii #1586 by Zortos, from jpkto, DahBard, skolvolt and lucastaonline), 1008/1009 `EDEN_UP_L1436_ENGINE_TRACKED=1` (Lichii #1436 by Zortos, from Lucas Borges' #1161), front `EDEN_UP_NEW_WAIT_BUILDER_SKIP=1` (waveydude's c2eb4e4, W-05: pipeline-building threads add no memory wait of their own), front `EDEN_UP_HOST_STACK_KIB=<256/512/1024>` (smaller host thread stacks; idea from CHI-GETSU's PR 1 to mihawk-99/PS5_Hookshot), 1020 `EDEN_UP_GFX_SCALE_TIER=<n>` (answers the game's graphics scale tier question, so the game can draw its own 3D smaller; from nxnative's notes on that service). | Built 13 Nov 23:57 and checked (same translation id). Not installed; its changes are in T184, where the scale tier switch was tried. Source: [`source/T183`](../../source/T183/). |
| T182 | cad9443 | T181 | T181 + Lichii draw and wait ports, all off by default, all keep the store: 0980-0982 `EDEN_UP_L1515_QUERY_CHEAP=1` (#1515, Zortos), 0981 `EDEN_UP_L1516_FENCE_CHEAP=1` (#1516, Zortos, from Lucas Borges' #1161), 0983/0985 `EDEN_UP_L1519_FAST_DRAWS=1` (#1519, Zortos), 0984 `EDEN_UP_L1521_KEEP_GAPS=1` (#1521, Zortos with Lucas Borges), 0986/0988 `EDEN_UP_L1520_WORDS_POOL=1` and `EDEN_UP_L1520_ASYNC_COPY=1` (#1520, Zortos), 0987/0988 `EDEN_UP_L1585_STATE_BLOCKS=1` (#1585, Zortos), 0989/0990 `EDEN_UP_L1639_PARK_WAIT=1` (PR #1639 by DuskDarf1). | Built and checked 13 Nov (same translation id). Not installed; its changes are in T183. Source: [`source/T182`](../../source/T182/). |
| T181 | c3fb14b | T180 | T180 + `EDEN_UP_WAIT_RECLAIM=1` (front, with core 0970/0971; off by default): a thread that waits more than 50 ms for a memory block asks the GPU thread to free graphics memory without waiting for a frame (drain, least recently used images, empty allocator blocks back to the pool, heap trim). Aimed at the deaths at the load from the field, where a thread waited 10 s for one 2 MiB block while no frame was drawn. | Scripted starts at the load from the field into the next area (handheld, 1x, 13 Nov): with it 3 of 3 got through; v3.9 without it, in the same round, 2 of 3. Source: [`source/T181`](../../source/T181/). |
| T180 | edc1452 | T179 | T179 + 0950/0951 `EDEN_UP_GPU_PASS_TIME=1` (GPU time per pass, game speed, which files are loaded; log only) and 0960 `EDEN_UP_BIG_DEPTH_NO_UPLOAD=<MiB>` (skip the creation upload of a big depth image). Off by default. Test build for testers, with play settings v3.9. | Play settings v3.9 as a whole, scripted (handheld, 1x, 13 Nov): 3 of 3 through the load from the field, 15.6 / 14.6 / 14.9 fps in the area after it. Later v3.9 starts at that load: 2 of 3 on T181, 1 of 2 on T184, with freezes of 3 to 9 s in the starts that got through. Pre-release `test-build-t180`. Source: [`source/T180`](../../source/T180/). |
| T179 | 7f154ed | T178 | T178 + 0940/0941 `EDEN_UP_TC_OOM_SPARE_FRAMES=<K>` (the out-of-memory collector spares images used in the last K frames). Off by default. | At the load from the field without the stand (scripted, handheld, 1x, 13 Nov): 4 of 6 got through. The spare hardly acts in the area after the field (10 of 600 frames). |
| T178 | cd99a52 | T177 | T177 + the copy engine's scratch in stripes when it cannot grow (0920, always on) with a reserve `EDEN_UP_DMA_SCRATCH_MIB` and a bad_alloc backstop (0921), table commits that wait instead of ending the session (always on) with a reserve `EDEN_UP_TABLE_RESERVE`, and 0930 `EDEN_UP_LOAD_HOLD=<ms>` (holds the game's loader at the start of an area's first big unpack while memory is freed); 0922 fixes. | Built and checked 13 Nov. Not installed; its changes are in T179. |
| T177 | cc2a0e8 | T176 | T176 + `EDEN_UP_GPU_READ_THROUGH=2` (bring the packed slot back first). Off by default. | Scripted starts at the load from the field (handheld, 1x, 13 Nov); the count for T175 to T180 together is in the 13 November changelog. Boot A/B: the driver's long-lived arena (T176) held 64 MiB less after boot, 31 fps with and without it. |
| T176 | da193eb | T175 | T175 + 0899 `EDEN_DESCRIPTOR_START_DIV=<n>` (descriptor queues start smaller) and driver lead-mesh-42/43 `RADV_PS5_LONGLIVED_ARENA` (long-lived shader objects in an arena of their own), both from heydemoura's heap memory research (his pull request 104); driver lead-mesh-44 (cache flush policy), 0910 (watchdog copies, then logs). Off by default. | Built and checked 13 Nov. Not installed; its changes are in T177. |
| T175 | dae9b29 | T173 | T173 + 0890-0897 (slot and table reserves, a table refusal no longer ends the session (0890, 0892, on), heap hold at an area change, drain to the pool) + 0900/0901 `EDEN_UP_GPU_READ_THROUGH=1` (GPU-side reads of packed game memory). | At the load from the field with a 33 s stand (scripted, handheld, 1x, 13 Nov): read-through 3 of 3 through, control 2 of 3. In the area after the field read-through cost speed: 11.6 to 14.0 fps against 15.6 and 15.7. |
| T173 | db9be76 | T172 + T170 | T172's driver disk cache write path + T170's memory switches (0870, 0880, 0885-0887). All off unless set. Keeps the store. | The whole-game shader set built on the console: the last 29,167 keys in 1,505 s, store 78,722 records (the whole set: about 55 minutes of pass time over nine starts, plus about 12 minutes to convert the recipe the first time); the next start skipped the step. At the load from the field, five memory arms: all crashed at the load. |
| T172 | da05715 | T166 | T166 + the driver disk cache write path: `RADV_PS5_CACHE_FAST=1` (buffered appends, index in batches, compaction when idle, a count line), `RADV_PS5_CACHE_THREADS`, `RADV_PS5_CACHE_EXIT_MS`; lead-mesh-32 to 35 and 39 to 41; 0844 waits for the driver's queued writes. Off by default. | Built 13 Nov; its changes are in T173. |
| T170 | 5260fb5 | T169 | T169 + 0880 front `EDEN_UP_HEAP_ADOPT_WIDE=<n>`, 0885 `EDEN_UP_TC_AREA_STALE=<MiB>`, 0886 `EDEN_UP_VMA_SLACK_MAP=<MiB>` (count only), 0887 fix. Off unless set. | Built 13 Nov; its changes are in T173. |
| T169 | bbd7c1e | T165 | T165 + 0870 front `EDEN_GUEST_SWAP_PACK_IN_PLACE=2` (waveydude's W-20, a20de88: a packed slot's bytes go to a block of their own first). Off unless set. | Built 13 Nov; its change is in T173. |
| T167 | 5c47ebe | T166 | T166 + 0845, 0848, 0849: changes that start a new shader store. | Not built. |
| T166 | f955130 | T165 | T165 + 0840-0844 (the before-play shader pass on every core, held in the background after the start, movie decoder off the shared cores, waiting for the driver cache) and driver lead-mesh-29 to 31 (disk cache switches). Off by default. Keeps the store. | First scripted start through the load from the field (13 Nov, with `EDEN_UP_PRESSURE_DRAIN=1`). A/B at that load: drain on 1 of 3, off 0 of 2. |
| T165 | 9f567b1 | T162 | T162 + 0810-0813 `EDEN_UP_SCALED_ONLY=1`, 0830 `EDEN_UP_SHADER_SET_PACK=1` (shader list about 900 MB to about 375 MB), 0833, 0820 `EDEN_UP_VRAM_MODE`, 0835 lost-write fix **on by default** (`EDEN_UP_DIRTY_PAGE_SPLIT=0` turns it off), 0836, 0837/0838 `EDEN_UP_INSTANCE_RUNS=1`. | Built 13 Nov; its changes are in T166. |
| T162 | 0d3863c | T160 + T161s | T160 + T161s (the shader set prepared before play, compute and task/mesh records) + 0790 `EDEN_POOL_LEDGER_EXACT=1`, 0791 `EDEN_UP_MEM_CENSUS_BURST=1`, 0789 fix. Off by default. | The before-play shader pass first ran on it (13 Nov); the full pass ran on T173. |
| T161s | 26916af | T157 | T157 + 0780-0788: the shader set keeps compute and task/mesh records too (`EDEN_UP_SHADER_SET_COMPUTE=1`, `EDEN_UP_SHADER_SET_MESH=1`), a build that never returns no longer hangs the boot. Off by default. | Its changes are in T162. |
| T160 | 4d58a4c | T151 | T151 + T153 to T156 + 0800-0802 `EDEN_UP_PRESSURE_DRAIN=1/2` (frees deleted buffers early when memory is short). Off by default. | Two scripted starts in handheld reached the end of the route, 31 fps median, no crash. Played by hand in handheld (13 Nov, about 18 minutes): crashed at the load from the field. |
| T157 | edd935d | T151 | T151 + 0770-0772 `EDEN_UP_SHADER_SET_PREPASS=1` (the shader set prepared before the game starts, list keys first, resumable, progress on the boot screen). Off by default. | Not installed; its changes are in T162. |
| T156 | d5e2ac9 | T151 | T151 + port streams 0740-0761: texture shapes map fix (on), shader removal refresh, keep good cache records, texture pool x2, exact empty submits, bounded build wait, idle spin, cold hint gate, guard early (GrowingBlackBeans' 0919) and more. Off unless noted. | Its changes are in T160. |
| T153 | a7d088c | T151 | T151 + 0685-0687 (boot pipelines kept until first use), 0690/0691 (GrowingBlackBeans' narrow and once-per-present read sync), 0695-0702 (memory ports from waveydude and Lichii), 0705-0708. Off by default. | Its changes are in T160. |
| T151 | e4d134c | T148 + T150 + T138 + T149 | Everything reviewed on 13 Nov in one tree: T148, 0671 `EDEN_UP_DMA_UNWRITTEN_FAST=1`, T138's 0594-0596, 0660 stamp skip, 0661 ASTC scan in 16 KiB pieces (on), 0662/0663 `EDEN_NX2_DEFER_WRITEBACK_OOM=1`, 0664/0665 `EDEN_NX2_UPLOAD_BACKOFF=1` (waveydude's). Off unless noted. | Played by hand 13 Nov, docked: 15 minutes, then a crash at the load from the field. In handheld, a crash at the same load after about 4 minutes. |
| T148 | d651082 | T146 | T146 + 0650 `EDEN_UP_STALE_TARGETS=1` (jpkto, Lichii #1571), 0655 `EDEN_UP_DEFER_PROTECT=1` (Lichii #1518), 0656 `EDEN_UP_VMA_BLOCK_MIB=<n>` (lethevimlet), 0642 `EDEN_UP_STALL_PROBE=1` (waveydude's W-12). Off by default. | Its changes are in T151. |
| T146 | 92d4b75 | T145 | T145 + 0640 `EDEN_UP_DRIVER_CACHE_EXIT_ONLY=1` (waveydude's 0931) and `EDEN_UP_DRIVER_CACHE_EVERY=<n>`, 0641 cold hint bounds (cerroverb, Lichii #1568; always on). | Played by hand 13 Nov from a cold first start: crashed in a village cutscene, then again on loading a field save. |
| T145 | 04f5c24 | T144 | T144 + 0630 two frames in flight (waveydude's, as GrowingBlackBeans ported it: `EDEN_UP_AHEAD_TWO=1` + `EDEN_UP_AHEAD_GUARD_SLOTS=2`), 0631. Off by default. | Its changes are in T146. |
| T144 | 3bc887b | T140 | T140 + driver lead-mesh-28 `EDEN_NX2_RADV_COPY_PROP_FREE=1` (the driver frees each finished branch's copy tables while it compiles). Off by default. | The eight heavy mesh compiles at the house door on a first start: up to 909 MB each without it, 78 to 89 MB with it, same picture. With it 2 of 2 scripted first starts got through into the village (13 Nov). |
| T141 | 8850b43 | T137 | T137 + driver patches 0620/0621 (cap or skip the same driver pass). Off by default. | Built 13 Nov; T144's patch replaced it. |
| T140 | e603ab5 | T139 | T139 + upstream core ports 0600-0611: loop skip (Lichii #178 Thibaut LÉAUX and #488 Marc Stampfli), register writes in one call (#1095 jpkto, via waveydude's 0916), flat range set (#481 Marc Stampfli), fast compute reject (#197 Andre Saddler). Off by default. | Its changes are in T144. |
| T139 | 28250e6 | T137 | T137 + 0597 `EDEN_UP_DOOR_WAIT=1`, 0598 `EDEN_UP_BUILD_GIVE_BACK=1`. Off by default. | Built 13 Nov; kept as a fallback only. |
| T138 | a7c6d6c | T137 | T137 + 0594 `EDEN_UP_SHADER_SET_WHY=1`, 0595 `EDEN_UP_FIRST_START_LIST_WRITE=1`, 0596 `EDEN_UP_SHADER_PREP_SOURCE_STAMP=1` (kept shaders survive a reinstall; after waveydude's 0925/0926). Off by default. | One cold start (13 Nov): the whole-game shader set's keys match the game's (43 of 43 sorted pipelines); they were not prepared in time. |
| T137 | c68c78e | T136 | T136 + 0593 front `EDEN_UP_BIG_STACKS=1` (log only: large heap requests by call chain). | Measuring build for the first-start wave (13 Nov). |
| T136 | 57c5d9a | T134 | T134 + 0592 `EDEN_UP_BUILD_BURST_LOG=1` (log only: which threads grow the heap while pipelines build). | Its change is in T137. |
| T135 | ed477f7 | T134 | T134 + front `EDEN_UP_ARENA_SPACES=1` (new heap arenas in 32 MiB spaces of their own, so idle ones can go back whole). Off by default. | Not built; T136 went on from T134. |
| T134 | efbee49 | T133 | T133 (081e222) + the two fixes for the crash at the house door of a new game, off by default: 0590 `EDEN_UP_HLE_REPLY_BUFFER=1` (the file-service thread keeps its reply buffers instead of allocating one per request) and `EDEN_UP_HLE_OOM_RETRY=1` (a refused allocation there is caught, memory is freed, one retry before any service code runs; test aid `EDEN_TEST_HLE_ALLOC_FAIL`), 0591 `EDEN_UP_DECODE_KEPT_LEVELS` (1 count, 2 act, 3 verify: async decodes of trimmed texture arrays are sized for the kept levels only, 321 MiB less at the first 3D scene). | `ocarina-local-88054da-773798` / Built 12 Nov 02:59 on the first try, 6 anchors, no compile fixes, independent build check PASS (`t134/VERIFY.md`; eboot sha256 7f14d75d16b8fd02...). No default flipped. Not yet on the console. |
| T133 | 081e222 | T132 | T132 (42be317) + the fixes for the first-start crash, all off by default: 0586 `EDEN_UP_RESUME_KEEP_COPY` (the parser keeps the clean submit copy of a command list instead of re-reading memory the game has overwritten; 1 count, 2 keep, 3 fallback; test aid `EDEN_TEST_FRAME_WAIT_MS`), 0587 `EDEN_UP_DRAW_ENUM_GUARD` (out-of-range shape numbers are dropped instead of crashing; 1 count, 2 act), 0588 `EDEN_UP_FRAME_WAIT_PROGRESS` (the present wait goes on while the graphics side makes progress, cap 30 s; `_IDLE_MS` 8000; diagnostic `EDEN_UP_STALL_WHERE`), 0589 `EDEN_UP_MOVIE_SAFE` (movie decoder errors are logged, not fatal; from Fritchii 30bddb3d7 + 9b767005f), and the fix for T132's `EDEN_UP_JIT_COMMIT_RECLAIM=3` (the clear path is now in the binary). | `ocarina-local-88054da-a2a127` / Built 12 Nov 02:34 on the first try, 6 anchors, no compile fixes, independent build check PASS (`t133/VERIFY.md`; eboot sha256 fcdb1a75b4fd3f33...). No default flipped. Not yet on the console. |
| T132 | 42be317 | T131 | T131 (2c4ed21) + the fix for the crash that ended Vampinity's play session, all off by default: `EDEN_UP_JIT_LEND_UNDER_FLOOR` (a refused JIT code-store piece borrows one 2 MiB block from the guest reserve, never under 16 blocks; 1 count, 2 lend), `EDEN_UP_JIT_COMMIT_AHEAD` (maps the next step early while there is room), `EDEN_UP_JIT_COMMIT_RECLAIM` (2 = pack guest memory before retrying; **3 = clear translated code instead of ending the session does NOT work in this binary**, fixed in T133), test hook `EDEN_TEST_JIT_COMMIT_REFUSE`; 0584 `EDEN_UP_TEX_TRIM_2D` (+`_CHECK`: top mip level left out of large single ASTC textures; from pablotz, Hookshot e460da1dd5), 0585 `EDEN_UP_LDS_BARRIER_ALL` (subgroup barrier in all programs; Hookshot dd2369ee42, our 0190 is the original rule). | `ocarina-local-88054da-f8ecab` / Built 12 Nov 01:54 on the first try, 6 anchors, no compile fixes. Build check: FAIL on one point (RECLAIM mode 3 texts missing: a thread_local folded away across the LTO boundary); everything else passes. Not yet on the console. |
| T131 | 2c4ed21 | T130 | T130 (a88a134) + three ports, all off by default: 0581 `EDEN_UP_LEAN_SSBO` (shaders that read game buffers get one shared helper and one switch instead of a copy per access: smaller shaders, shorter compiles; part of the shader-prep stamp, so turning it on starts a cold store; from Duck912's Eglantine change 9a362357a2), 0582 `EDEN_NX2_PAGE_RANGE_WALK_AHEAD` (+`_VERIFY`; waveydude's 0920: a kept answer for the page-range question per thread), 0583 `EDEN_UP_AHEAD_READ_SYNC_AUTO` (the too-bright second after a cut through black: read sync only around black frames; `=<ms>`, 1 = 1500). | `ocarina-local-88054da-347a4c` / Built 11 Nov 23:59, 6 anchors, 0 compile fixes, independent build check PASS (`t131/VERIFY.md`). Not yet on the console; first test is the off-cost gate T130 / T131 / T130. |
| T130 | a88a134 | T129 | T129 (459882d) + crash fixes and install easing, all off by default unless noted: waveydude's JIT jump-site table in 128 shards (`EDEN_UP_JIT_SITE_SHARDS`), 0579 ASTC opacity scan in 16 KiB pieces (`EDEN_UP_ASTC_SCAN_CHUNKS`, 2 = verify), memory waits (`EDEN_UP_NEW_WAIT_MS`); the heap test aid now reaches the heap steal (`EDEN_TEST_HEAP_STARVE` → `EDEN_UP_HEAP_STEAL`); 0580 (0557's switch read only with fast draw on); `EDEN_GUEST_SWAP_AHEAD_MIB=auto` picks the value from the console's firmware; keyless start (a .nup starts when both prod.keys and the firmware files are absent; port of heydemoura PR #94; always active, old behaviour when the files are present); the settings reader trims Windows line ends and stray spaces (always active). Built 11 Nov 22:23, package `ocarina-local-88054da-40bf59`. Notes: `t130/`. | - (in the text before) |
| T129 | 459882d | T128 | T128 (daba930) + the crash fix `EDEN_UP_HEAP_STEAL` (front: a heap request that would be refused is served from an arena no thread is using; 1 count, 2 serve, 3 serve + re-home; test aid `EDEN_TEST_HEAP_NO_GROW`), 0577 `EDEN_UP_PREP_UNREAD_HANDLE` (the hitch at a first draw: kept shader translations are no longer refused over a handle word they never read; `_VERIFY` compares byte for byte), 0578 `EDEN_UP_STALE_BACKING_FIX` (port of Lichii #1199 + the release half of #1236; `_VERIFY` counts only), `EDEN_UP_ASTC_PENDING_STATS` (log line). All off by default. Built 11 Nov 18:01, package `ocarina-local-88054da-168c42`. Notes: `t129/`. | - (in the text before) |
| T128 | daba930 | T126 | T126 (4893212, no 0566 census) + 0567 `up-ahead-read-sync` (the door fix decider for the copy guard's too-bright second), 0568 early read trace, 0569 guard held age, 0570 GC write-back skip, 0571 `EDEN_UP_RADV_OOM_LEND`, 0572-0575 measurements (census of unmapped images, DMA miss stats, empty draw stats, UBO in place live), 0576 `EDEN_UP_FAST_TRANSLATE`. All off by default. Never installed on its own: its queue runs on T129. Notes: `t128/PLACEMENT-NOTES.md`. | - (in the text before) |
| T127 | ecd79a0 | T126 | T126 (4893212) + 0566 `up-draw-census` (`EDEN_UP_DRAW_CENSUS`, live, log only: on a sampled pair of frames it fingerprints every draw and prints how many repeat the last frame, run lengths of same-state draws, register writes per draw). A DIAGNOSTIC build: it adds plain loads on the per-method path when off, so it is not gated for speed and not for play. Tip of branch `local/T126`, also `local/T127`; build script `t127-build.sh`. | Built 11 Nov: package `ocarina-local-88054da-e23230`, eboot ee8dd07de115132a, 6 anchors skipped. Tests `queue-t127a.json`: the census standing at the heavy spot and on the walking loop. |
| T126 | 4893212 | T122 | T122 (452f177) + nine reviewed, switch-gated drafts, every one off by default: 0557 `up-l974-chain` (`EDEN_UP_L974_CHAIN`), 0558 `up-l1216-chain`, 0559 `up-l1161-draw` (ports of Lichii #974, #1216, #1161's draw part: the fast-draw shortcut applies to more draws; counters on the 'Fast draw per second:' line), 0560 `up-report-no-alloc` (boot only), 0561 `up-area-budget` (`EDEN_UP_AREA_BUDGET`: the area clean-up deletes at most what a burst brought in, returning images open no window; the pause-menu fix), 0562 `up-dma-miss-wait`, 0563 `up-ubo-share`, 0564 `up-ubo-bind-trim`, 0565 `up-writeback-bands` (`EDEN_UP_WRITEBACK_BANDS`, armed: the collector's write-back in bands through a buffer kept from boot; the fix promised to waveydude). Drafts, each reviewed; placed with a sorted-line proof that no + or - line changed outside live_switch.h. Branch `local/T126`, worktree `t126-wt`. 38 live switches. | Built 11 Nov 10:46: package `ocarina-local-88054da-45907b`, eboot 8e5547b7daf582cd, code 0x02c3aa90, 6 anchors skipped. Not on the console yet. Tests `queue-t126a.json`: gate, heavy spot, area budget on the menu route, a door walk and the forest exit, write-back bands with verify at the forest exit, per-draw switches live at the heavy spot. |
| T125 | 69c9cfa | T123 | T123's tree with waveydude's corrected build O at his pinned commit a1f17a3: his `0912-build-o-on-t120-idle-textures.patch` (blob 0f7bf48: gate also covers the compile, empty pool reads as 1, RT evict keeps read-back targets, census lock), his README, `gfx_census.cpp`, `pool_free_value.h`, `performance.cpp`, test file; ours 0920-0923 on top, unchanged. Branch `local/T125`, worktree `t125-wt`; report `t125/REPORT.md`. No ThinLTO (that is T124). | Built 11 Nov 10:13: package `ocarina-local-88054da-19119e`, 6 anchors skipped. Not on the console yet; tests `queue-t125a.json` (gate with his switches off, standing at the heavy spot, forest exit / pause menu / field overlook with his preset). |
| T124 | b08fe54 | T122 | T122 (452f177) + ThinLTO on video_core only: `tools/build-headless-native.sh` exports `EDEN_PE_VIDEO_LTO=1` (patch 0319, in the tree unbuilt since 8 Nov: `-flto=thin -march=znver2` on video_core, core and common outside LTO). Branch `local/T124` in worktree `t124-wt`; T123 stays HELD and is not part of it. | Built 11 Nov 10:08 on the second try (first failed at the link: `ld.lld: error: unknown argument '-flto=thin'`; patch 0556 drops the link option, commit b08fe54): package `ocarina-local-88054da-e45e94`, eboot 4197e26b2f532e24, code 0x02c35bd0 (T122: 0x02c2e350, +30 KiB), 6 anchors skipped. Not on the console yet. No result: gate `queue-t124a.json` (village standing starts, and two starts standing at the heavy spot between T122 legs in queue-t122a and queue-t122b). |
| T123 | 2d2ee9c | T120 | T120 + waveydude's branch `ocarina-t120-build-o` (bd76d23) taken as it is: core patch `0912-build-o-on-t120-idle-textures.patch` (pipeline out-of-memory retry, render-target eviction `EDEN_NX2_RT_EVICT_PRESSURE=<frames>`, pipeline builds take turns `EDEN_PIPELINE_MEMORY_GATE_MIB`/`_MS`, deleted buffers and images released early `EDEN_NX2_BC_PENDING_MIB`/`EDEN_NX2_TC_PENDING_MIB`, native oversized depth target, idle-texture sweep `EDEN_NX2_IDLE_TEXTURE_PRESSURE=1`, `EDEN_NX2_TRANSCODE_BATCH_LAYERS`), `headless/gfx_census.cpp` (`EDEN_GFX_CENSUS=1`), `tools/eden-mem-report.py`, preset `docs/presets/env-t120-build-o-0400486024dec000.txt`; driver lead-mesh-26/27 are his two patches. On top, ours renumbered: 0920 (was 0550, lookup a leaf), 0921 (0551, three live switches), 0922 (0553, hot pages), 0923 (0555, eleven live switches). Our ports 0552 and 0554 are gone (T121 and T122 are not to be installed any more). One change of ours in his front function: an empty pool reads as 1 byte, not 0. Built 11 Nov 07:03 in 5 min 48 s, package `ocarina-local-88054da-5ba11e`, eboot 6dad4c30aca55b4a, 6 anchors skipped. Gate `t123-gate` (standing starts) then Vampinity's two crash routes with his preset. | - (in the text before) |
| T122 | 452f177 | T121 | T121 + 0554 `waveydude-pipeline-memory-gate` (`EDEN_PIPELINE_MEMORY_GATE_MIB`, `_MS`, and ours `EDEN_PIPELINE_MEMORY_GATE_WORKERS=1`; front `eden_pool_largest_free`), driver lead-mesh-27 (waveydude's NIR analysis guard), 0555 `up-live-switches-bundles` (eleven more live switches, six of them armed). Everything off by default. Built 11 Nov 06:42 in 7 min 45 s, package `ocarina-local-88054da-db167a`, eboot e22169b01973f5bd, 6 anchors skipped. Not installed until `run-t122.log`'s wrapper does it after the T120 queue; gate `t122-gate` (standing starts) first. | - (in the text before) |
| T121 | c4bfcce | T120 | T120 + four patches and one driver patch, every new switch off by default. 0550 `up-address-lookup-plain-walk`: `GpuToCpuAddress` is the range check, one plain load of the page-cache switch (`Common::LiveSwitch::Peek`, new) and the always-inlined walk; the cache is `GpuToCpuAddressCached`, reached by a forced tail call. Checked in the ELF: a leaf again, as in T116 (T117-T120 pushed 4 registers at every lookup). 0551 `up-live-switches-three-more`: `EDEN_NX2_FLUSH_DRAWS`, `EDEN_UP_UPLOAD_RUNS`, `EDEN_UP_ASYNC_DRAW_WAITS` live (job G's drafts, reviewed). 0552 `waveydude-rt-evict-pressure-pipeline-retry`: `EDEN_NX2_RT_EVICT_PRESSURE=1` (+ `EDEN_NX2_RT_EVICT_AGE_FRAMES`), `EDEN_NX2_GRAPHICS_PIPELINE_OOM_RETRY=1` (live); driver lead-mesh-26 `RADV_PS5_SCRATCH_WAVES_PER_CU` (waveydude's patch as it is). 0553 `up-hot-pages`: `EDEN_UP_HOT_PAGES=1` (Fritchii d20c32704c; clean mode only, refuses with the copy guard). 0549's text corrected. Built 11 Nov 05:23 in 4 min 55 s, package `ocarina-local-88054da-d37177`, eboot fd72d9044f98010f, 6 anchors skipped. Two earlier T121 packages (176b41, a86b10) were compile checks. Gate: standing starts, old (stand-tracker's T120 controls), new (`t121-gate`), old (`t121-gate-old`), from about 05:40. | - (in the text before) |
| T120 | 34bb8fd | T119 | T119 + 0549: the GPU page cache (0541) and the unswizzle threads (0542) cost nothing when off. T119 failed its gate on speed: 17.4 / 17.8 fps in t116-k's control env against 18.4 / 18.8 / 18.5 on T116 in the same hour, with every new switch off. 0541 had a `thread_local` with a destructor declared in `MemoryManager::GpuToCpuAddress` ahead of the switch test (touched at every address lookup; a call on the PS5); 0542 ran every texture unpack through a closure. Now the per-thread table is a plain pointer inside the switch's branch, and with neither helpers nor 16-byte units asked for `SwizzleImpl` runs the loops as they were before 0542 (checked off the console against the old code in 43,450 cases, 0 differ). The cause is my reading until the T120 gate confirms it. 6 skipped anchors. eboot a8fd721b2b7050b2, package ocarina-local-88054da-820e4d (symbols kept beside it). Installed 11 Nov about 02:50 by `run-t120.sh`; `queue-t120.json` = the gate batch t120-w, then everything T119's queue had left. | - (in the text before) |
| T119 | 5f49ec7 | T118 | T118 + the live test bench (Vampinity, 11 Nov 01:45: switches that can change at run time are tested by flipping them in one start). 0546 + 0548: seven more switches can be changed while the game runs (`EDEN_UP_LIVE_SWITCHES=1`, common/live_switch.h): `EDEN_UP_FRITCHII_USAGE_TRACKER`, `EDEN_NX2_QUERY_WAIT_ONCE`, `EDEN_UP_GPU_PAGE_CACHE`, `EDEN_UP_UNSWIZZLE_THREADS` (0 to 4; helper threads are now made at first use and a smaller value uses fewer of them), `EDEN_UP_COND_BACK`, `EDEN_UP_SWIZZLE_UNITS`, `EDEN_UP_AHEAD_ALWAYS` (upstream's frames-ahead=2). Without the live mechanism each is what env.txt gave at boot, as before. Not live on purpose: `EDEN_UP_BACK_DRAW_CHEAP` (it keeps bookkeeping only while on). 0547 `EDEN_TEST_DISCARD_SAVE=1`, a TEST switch, never for play: the game works on a session copy of its save under `/test-discard`, the save itself is not written to, so a runner can skip putting the save back. The reworked helper pool was checked off the console under the thread sanitizer (13,940 runs, count changing 0-4, no race, no hang). Three builds; the last is the one that counts: eboot cadd11c668d5ac64, package ocarina-local-88054da-913778 (symbols kept beside it; earlier: eboot 167740d626b930c9 without 0547/0548, eboot 3b7580eea14b28cd without 0548, neither installed). 6 skipped anchors. Installed 11 Nov 02:29 by `run-t119.sh`; `queue-t119.json` runs a warm-up batch, 13 live plans, then the batches that cannot be live. | - (in the text before) |
| T118 | d4c0839 | T117 | T117 + statistics, all off by default: 0545 `EDEN_UP_SUBMIT_STATS=1` (drain design stage 1, nothing behaves differently with it: every 10 s the submissions by who asked for them (draws, astc, fence, fence flush, list copy, idle, finish, wait, present, other), the waits for each, what sends the deferred submissions and how long they sat, the front's macro memory reads by outcome), RADV series lead-mesh-25 (the driver's wait lengths, `radv/ps5 waits:` on stderr with the same switch). Also: the app logs `EDEN_GUEST_START` where the test script's clock starts (postprocess.py reads it), `EDEN_UP_SWIZZLE_UNITS` logs once when on, the starve test's line names its scope, and the own-memory block table holds 8,192 entries (waveydude's 858ddae0c; 4,096 in T116/T117). One failed build on the way (a brace-less `if` in my own front edit). Reader for the new lines: `submit-stats.py`. 6 skipped anchors, as before. eboot 9c636915dd9a7bd0, package ocarina-local-88054da-71c44e (symbols kept beside it). Not installed: `run-t118.sh` + `queue-t118.json` (batch t118-s, 5 runs) are ready but not started. | - (in the text before) |
| T117 | 7a2de40 | T116 | T116 + four speed switches from upstream, all off by default: 0541 `EDEN_UP_GPU_PAGE_CACHE=1` (Eglantine b1e650849e via Fritchii 85a33019b7: each thread remembers its last GPU-address page lookups), 0542 `EDEN_UP_UNSWIZZLE_THREADS=<1-4>` (Lichii #573 via lethevimlet/oot-bc250 f47ae1e92a: a new texture's block-linear data of 1 MiB or more is made plain on helper threads), 0543 `EDEN_UP_COND_BACK=1` (Eglantine d3612f82b1 by kraibse via Fritchii 1c8474ee96: the back GPU thread evaluates NVN's conditional-render check, so the front no longer waits for the back at each one; `=2` only verifies and counts), 0544 `EDEN_UP_SWIZZLE_UNITS=1` (Lichii #784 via Fritchii db3fdb2927: that data is copied in 16-byte units from a table; same bytes as the old code in 20,982 offline cases). Two failed builds on the way, both from the front's build-time text edits of the macro runner (`headless/macro_native.cmake` rewrites every write callback spelled as a lambda argument on its own line, 12 spaces in): 0543's dry run uses a named lambda for that reason. 6 skipped anchors, as before. eboot 59736642a9c08050, package ocarina-local-88054da-e29cd3 (symbols kept beside it). Not installed: `run-t117.sh` + `queue-t117.json` (batch t117-a, 14 runs) are ready but not started. | - (in the text before) |
| T116 | 6db9343 | T115 | T115 + three more reviewed Job E drafts, all off by default: 0537 `EDEN_UP_DRIVER_BUILD_LOG=1` (log only: driver pipeline build times, compute translations on the GPU thread), 0539 `EDEN_UP_SHADOW_ROWS=1` (eight more register shadow rows, on top of `EDEN_UP_FRITCHII_SHADOWMORE`), 0540 `EDEN_UP_ASYNC_DRAW_WAITS=1` (with async translation, a draw without a depth buffer is translated at once instead of skipped; credit rdenno 7a940ca). 0538 `EDEN_UP_BUFFER_OVER_BUDGET` was built once and taken out: it rewrites the `vk::Check(vmaCreateBuffer(...))` statement that `tools/prepare-vulkan-port.py` anchors on, so the front's refused-buffer handling was skipped at build time (a seventh [ANCHOR-SKIPPED]); it needs a v3 that leaves that statement alone. Rebuilt at 00:05 on 11 Nov with the table of own-memory blocks at 4,096 entries (1,024 were all taken at waveydude's Town gate with `EDEN_HEAP_LARGE_KIB=256`) and 'large_entries=N of 4096 table_full=M' in the `EDEN_HEAP_MID` line. eboot 2815f78aeea2c397, package ocarina-local-88054da-ee00ee (the first two builds, 218b9450d2dd9c34 and before, were never installed). `run-t116.sh` installs it after queue-t114 and runs `queue-t116.json`: t116-h (heap holders), t116-u (upload runs), t116-d (build log, shadow rows, async draw waits). | - (in the text before) |
| T115 | a3d1b19 | T114 | T114 + two Job E drafts in their reviewed v2 form, both off by default: 0535 `EDEN_UP_HEAP_HOLDERS=1` (port of Mihawk's 0230 / PS5_Lichii 70b85df: idle shader IR pools keep at most 4 MiB, upload scratch over 8 MiB is freed every 256 frames, descriptor queues start smaller and grow back at most to today's size) and 0536 `EDEN_UP_UPLOAD_RUNS=1` (port of zortos293/Lichii #1245 and #1246 by jpkto: in-order stream uploads recorded as one command, dispatch barriers fused). The front 'heap plugs' draft is NOT in it (two reviewers: do not build). Compiled on the first try. eboot 0061fa357dbd7fa2, package ocarina-local-88054da-d3abbe. Never installed: T116 holds it. | - (in the text before) |
| T114 | 277c89c | T113 | T113 + `EDEN_UP_HEAP_WAIT_GPU_MS=<n>` (front + patch 0534: a thread that builds a pipeline itself at run time, the GPU thread at first sight, waits up to n ms for memory, once per build; off by default), `EDEN_TEST_HEAP_STARVE_GPU=1` (the starve test aims at those builds) and `EDEN_UP_SWAP_OUT_WHILE_BACK=1` (the guest memory packer still sends out slots untouched for twice the cold time in a tick where more than 8 slots came back; off by default). Compiled on the first try. eboot f5cdc8836199ce11, package ocarina-local-88054da-5a86ae. `run-t114.sh` installs it after queue-t112 and runs `queue-t114.json`: t114-a, t114-g1, t114-g2, t111-s. | - (in the text before) |
| T113 | 02ded2b | T112 | T112 + **waveydude's six commits** (issue 21, 10 Nov; his tree on T85: 5cecce1, 458df9a, 357f884, 5a7cd91, 11e7621, c593ef4), all his work, merged onto our heap code: `EDEN_HEAP_LARGE_MIB` / `EDEN_HEAP_LARGE_KIB` (requests from that size get memory of their own, given back when freed; off = 32 MiB as before), `EDEN_HEAP_MID` and `EDEN_HEAP_CLASSES` report lines, medium heap blocks retried with small pages, the driver asks the app for memory when it has none (RADV lead-mesh-22 + `eden_radv_out_of_memory`), RADV lead-mesh-21 (copy-prop allocation failure), 23 (a pipeline with no vertex shader fails instead of being drawn), 24 (the shader compiler's scratch growth retried with smaller blocks), and as our 0531 / 0532 / 0533 his 0487 (Lichii #1105 worker cleanup), 0910 (a driver out-of-memory fails that pipeline, placed by hand) and 0911 (descriptor limit guard). Three merge conflicts, all additive. Compiled on the first try, driver rebuilt (8 min 53 s). eboot 599cb7376000ba35, package ocarina-local-88054da-1711ea. Never installed: T114 holds it. | - (in the text before) |
| T112 | d316be4 | T111 | T111 + 0530 EDEN_GBB_NAN_GUARD and EDEN_GBB_POSITION_INVARIANT: port of GBB's patch 0915 (issue 21, 10 Nov; the fix PS5_Lichii v1.20 ships as 0229, from notquiteog/Dragoon 395547c and NX2navi 0007 / 0027) under his switch names, so his env file works here unchanged. Positions are decorated Invariant; float colour outputs are stored without NaN (to 0) or infinity (clamped to +-1e30). Both off without the switch (exact 1). Both names are in the prepared store's stamp, so a flip starts that store empty and converts the shader set again. Compiled on the first try. eboot 768fe3f4740ac0b7, package ocarina-local-88054da-090c99. Installed 10 Nov 22:32; queue-t112 ran t112-n, gbb-guard, t100-c2, hogcal on it. | - (in the text before) |
| T111 | bfef9c2 | T110 | T110 + 0529 shader set: the records of live programs are prepared first. Three kinds of pass: the programs an earlier session noted at shutdown (new file prep_shader_set.live), then the file in its own order as before, then while the game runs a pass over the records of whatever programs go live. Records layout 3 (the file says which program each record uses, so a pass can skip records without reading them; a layout 2 stamp does not hold, the set converts once more, about 4 min). Compiled on the first try. eboot bb8ee30ab02c5ffe, package ocarina-local-88054da-e56efa. Never installed: T112 followed 20 minutes later and holds it; its test t111-s runs on T112. Nothing changes without EDEN_UP_SHADER_SET. | - (in the text before) |
| T110 | ba90410 | T109 | T109 + 0528 shader set records layout 2: a record is its fact ids and key, each used fact and each used program's lowered code is stored once, and ShaderSet::ReadRecords builds the environments again as the records are read. Compiled on the first try. eboot 198c006743a887ba, package ocarina-local-88054da-c378c7. Conversion of Ocarina's full set: 4 minutes and 860 MB (T108: 67 minutes, 4,311 MB). | - (in the text before) |
| T109 | 337793c | T108 | T108 + 0527 shader set: the converted records are written in 8 MiB pieces (on T108 the conversion of the full set was 4,014 s of writing 4,311 MB), EDEN_UP_SHADER_SET_RECONVERT=<n> (a number in the stamp, to convert once more), a progress line per 512 MB. eboot 9d7c16656fc6c36c, package ocarina-local-88054da-29096e. The dev release T108 is NOT built from this: see devrel-t108. | - (in the text before) |
| T108 | 171aca9 | T107 | T107 + 0526 EDEN_UP_SSBO_SIZE_CAP (viejunerd v1.219.029 patch 0082, merged by hand and put behind a switch: a word past 256 MiB after a storage buffer pointer is not a size; the Kokiri Forest load crash others report on issue 21). eboot 2bb7e77facfee6fd, package ocarina-local-88054da-3f8172. Off by default. | - (in the text before) |
| T107 | 21d6156 | T106 | T106 + 0525 EDEN_UP_ADPCM_SIGN_FIX (Lichii PR #1073 by justin-wq1337, shipped in Fritchii v5.6: the ADPCM sign at decode.cpp:151; the crackle when the banner after a song is played shows; hearing it needs a save that knows the song). eboot 3a42567cb024434f, package ocarina-local-88054da-40e4ba. Off by default. T106 was never installed: its batches run on T107. | - (in the text before) |
| T106 | b6a9299 | T105 | T105 + Fritchii 5.6 drafts, applied cleanly and compiled on the first try: 0522 EDEN_UP_SHADER_SET_STREAM (+_VERIFY) and EDEN_UP_SHADER_SET_INDEX (the over-cap model shader file read in streamed passes; only the 1,140 indexed sources read), 0523 EDEN_UP_FRITCHII_DEPTH_CLEAR (EXP56), 0524 + front headless/vulkan_gc_downloads.inc EDEN_UP_GC_ONE_WAIT (EXP57). eboot 6e26b8f0dec73ba0, package ocarina-local-88054da-8e884e. Off by default. T105 was never installed: its batches run on T106. | - (in the text before) |
| T105 | e5cfbf3 | T104 | T104 + memory drafts (.v2), applied cleanly and compiled on the first try: 0521 EDEN_UP_VMA_TRIM (+_BLOCK_MIB: new images fill holes first, no new 16 MiB blocks); front src/guest_memory_service.inc: EDEN_UP_PACK_SHARED, EDEN_UP_PACK_PRESSURE_MS (+_MIB, _COLD_S), EDEN_UP_PACK_ON_REFUSAL (cold guest memory packed into shared 2 MiB slabs, after PS5_Lichii 2cc7711af). eboot e7f6341aa3e6c930, package ocarina-local-88054da-c01f8d. Off by default. | - (in the text before) |
| T104 | a0406f3 | T103 | T103 + 0520 EDEN_UP_LANDING_TRACE (a diagnostic: each present logs whether it ran ahead, and each small piece of GPU-written data that lands in guest memory logs address, size and first bytes; to find the reading behind the over-bright second after a cut). eboot 8b1b91d5489d8924, package ocarina-local-88054da-025f44. Off by default. T101, T102 and T103 were never installed: their batches run on T104. | - (in the text before) |
| T103 | 1827a86 | T102 | T102 + texture drafts (.v2), applied cleanly and compiled on the first try: 0518 EDEN_UP_TC_KEEP_REMADE (+_MIB, _MIN_MIB: large converted ASTC that keeps being remade is kept) and EDEN_UP_TC_TRACE (+_MIB, Lichii #1130), 0519 EDEN_UP_ASTC_BC1_ALL (a picture trade: testing only, play-env use is Vampinity's call). eboot c1af00d917d29e91, package ocarina-local-88054da-6ebe5b. Off by default. T101 and T102 were never installed. T103 was not installed either: see T104. | - (in the text before) |
| T102 | 5cf5f17 | T101 | T101 + drafts (.v2), applied cleanly and compiled on the first try: 0516 EDEN_UP_ASTC_BATCH_MIB (+_VERIFY: the big ASTC texture's GPU decode in row bands), 0517 EDEN_UP_MEM_CENSUS (+_MIB); front: minimap steering (minimap-steer/steer.diff, the STEER script line; first build that has it; the harness's PC test passes in the VM). eboot 4363425fd5699509, package ocarina-local-88054da-df530c. Off by default. | - (in the text before) |
| T101 | ab99ce3 | T100 | T100 + wave 3 drafts (.v2), all applied cleanly and compiled on the first try: 0512 PS5_Lichii 0202 EDEN_UP_JIT_COLD_CHUNKS (JIT slow paths in 256 KiB cold chunks), 0513 Fritchii usage tracker run fill (EDEN_UP_FRITCHII_USAGE_TRACKER, _VERIFY), 0514 Lichii #1131 EDEN_UP_BANK_HASH_SKIP, 0515 javocsoft arbiter spin (EDEN_UP_ARBITER_SPIN_US=<us>). eboot 7844bd75f93d128a, package ocarina-local-88054da-93b04c. Off by default. | - (in the text before) |
| T100 | 6fc56ca | T99 | T99 + 0511 EDEN_UP_AHEAD_LOAD_WAIT (a frame ahead, the present waits for its own frame while the load-wait test says unsteady and 700 ms after: for the over-bright second after a cut from black) + front: EDEN_TEST_HEAP_STARVE=<every>[,<attempts>] (a test: pipeline builder requests refused with no memory taken away). eboot 37716ff7bb7ff74d, package ocarina-local-88054da-5a5b23. Off by default. T99 itself was never installed: its batches run on T100. | - (in the text before) |
| T99 | 7829cc9 | T98 | T98 + drafts, rebased onto T98: 0508 Djihads80 EDEN_UP_ASYNC_TRANSLATION (new pipelines translated on translator threads; a draw waits 2 ms a pipeline / 4 ms a frame, then is skipped), 0509 EDEN_UP_STAGE_CACHE (+_MIB, 32), 0510 Lichii #1143 EDEN_UP_EVICT_KEEP_SSBO. Port script: two EmitSPIRV sites, three cfg_offset CFG sites. eboot de4f7a49e05004ef, package ocarina-local-88054da-8371b0. Off by default. | - (in the text before) |
| T98 | 9b94ecc | T97 | T97 + drafts: 0505 Lichii #878 EDEN_UP_IR_FREE (+_RUNTIME, _LOG), 0506 BC-250 EDEN_UP_STAGING_KEEP / _KEEP_MIB / _STEPS, 0507 EDEN_UP_OOT_ZSTD_STREAM (+_VERIFY, _BUDGET_MIB). All compiled on the first try. eboot 69cb3f8784eba742, package ocarina-local-88054da-6d3991. Off by default. | - (in the text before) |
| T97 | b85dfa9 | T96 | T96 + 0504 EDEN_UP_AHEAD_GUARD_FRONT (the split's front names the constant buffer pages a frame's lists bind and the guard takes them; for the over-bright frame after a scene cut). eboot 46214b114465c51e, package ocarina-local-88054da-d03895. Off by default. | - (in the text before) |
| T96 | be22656 | T95 | T95 + 0503: the shader set reads free memory from the front on the PS5 (eden_free_memory_bytes in headless/performance.cpp: the pool's largest free block); T94's run B refused with 'free memory is unknown on this platform'. eboot ea2a163bb7b9b60e, package ocarina-local-88054da-6746d5. | - (in the text before) |
| T95 | 1a9ac7b | T94 | T94 + 0502 EDEN_UP_AHEAD_GUARD_ALL_WRITES (while a guard is up a guest write to any page the caches track is copied first). eboot 9569288c7454dadd, package ocarina-local-88054da-88380d. Off by default. | - (in the text before) |
| T94 | dd65cb3 | T93 | T93 + 0501 shader set v3.1 (EDEN_UP_SHADER_SET, EDEN_UP_CANONICAL_KEYS, EDEN_UP_SHADER_SET_PREP_ALL; draft rebased onto T93: one hunk merged with 0499, the constructor block moved for the port script's anchor, AtomicFile::Bytes() renamed). eboot c120352d57e24135, package ocarina-local-88054da-9040b2 (third build; first two failed). All new switches off by default. Recipe on the PS5: cache/shader/0400486024dec000/oot-v131072-cache-v54.nx2recipe. | - (in the text before) |
| T93 | (never installed) | T92 | T92 + 0500 EDEN_UP_AHEAD_GUARD_GRANULE. eboot 041871761b88feac, package ocarina-local-88054da-28603a. Superseded by T94 before its batch ran. | - (in the text before) |
| T92 | fe20e4a | T91 | T91 with the fixed ports (0494 UB-056: a waited pipeline goes to the front of the builder queue, RADV compiles only on builder threads; 0495 UB-128: no stale marks while a frame ahead, GuestBytes flag) + 0498 EDEN_UP_HITCH_TRACE + 0499 EDEN_UP_MESH_CACHE. eboot 0e21aea0e98e8e81, package ocarina-local-88054da-da296c. All new switches off by default. T90's and T91's 0494/0495 were the unfixed drafts: do not test FAST_CFG or SKIP_STALE_UPLOADS on those two builds. | - (in the text before) |
| T91 | 62e6249 | T90 | T90 + 0496/0497 EDEN_UP_AHEAD_GUARD=3 (copy and hold: a guest write made after the present to a copied page is applied to the caches only after the frame's fence, and leaves the GPU-written ranges at once; writes made before the present are gathered at the present). eboot 7b65a56dcba6d27f, package ocarina-local-88054da-0c0d8c (second build; the first, bc8999, held every write and was never installed). All new switches off by default. | - (in the text before) |
| T90 | 92ea58c | T89 | T89 + 0494 EdGlantine UB-056 (EDEN_UP_FAST_CFG: fast CFG lookup + claim-once waited pipeline builds) + 0495 UB-128 (EDEN_UP_SKIP_STALE_UPLOADS) + front hook after batched write-back; drafts, review pending. eboot 7a43be684c77794a, package ocarina-local-88054da-9bcc97. All new switches off by default. | - (in the text before) |
| T89 | d867110 | T88 | T88 + 0493: copy mode also serves texture handle and storage buffer pointer reads from copies (AheadGuard::ReadGpu), guard set three frames back by default, miss counter. eboot 234d4d36b243bd8c, package ocarina-local-88054da-1c43ad. | - (in the text before) |
| T88 | 3679b12 | T87 | T87 + 0492 EDEN_UP_AHEAD_GUARD=2 (copy mode: a buffer page of the frame in flight is copied before a game thread writes it; the GPU thread reads the copy until the fence) + front: EDEN_UP_HEAP_RESCUE (a request about to be refused is asked of every arena), EDEN_UP_HEAP_WAIT_MS (pipeline builders wait for memory), EDEN_TEST_POOL_HOG_MIB (test: takes pool memory away). eboot 755daff5f50b05b6, package ocarina-local-88054da-638ebb. All new switches off by default. T87 result: guard =1 clean (0 glitches in 3 of 3) but 13.1 fps vs 18.0. | - (in the text before) |
| T87 | c5141ad | T86 | T86 + 0491 EDEN_UP_AHEAD_GUARD (run a frame ahead: a game thread that writes a buffer page the frame in flight may still read waits for that frame's fence; _SETS, _MAX_MS, _GPU_ESCAPE) and EDEN_UP_AHEAD_ALWAYS (no second wait). eboot c37d5c3d0eefd15d, package ocarina-local-88054da-2a0af7. All new switches off by default. First test: batch t87-a, 10 Nov. | - (in the text before) |
| T86 | dba1b9f | T85 | T85 + 0487 Lichii #1094 list words, 0488 #1016 timing stats, 0489 EDEN_UP_UBO_AHEAD (per-frame uniform copy for one frame ahead, _STATS/_VERIFY/_LARGE), 0490 Fritchii download landing. eboot 5602e478fcef3fc0, package ocarina-local-88054da-43e3f8. All new switches off by default. | - (in the text before) |
| T85 | ba7a788 | T84 | T84 + 0482-0483 GrowingBlackBeans diff words + trust copy (frame race fix, EDEN_GBB_TRUST_COPY), 0484 shader prep stats (Fritchii v5.4 check), 0485 Lichii #1056/#1055 back macros + list fetch, 0486 Lichii #1028 async read-back. eboot 8c04000889ae11f4, package ocarina-local-88054da-f3efcf. All new switches off by default. Published 9 Nov as pre-release ocarina-dev-t85 (branch ed3c5a0). | - (in the text before) |
| T84 | d7c99f9 | T83 | T83 + 0478 live switches, 0479 pipeline list keep, 0480 shader prep, 0481 Lichii #949 (drain-free acquires, ship2 feed, UBO keep, descriptor replay); front: Lichii #961 zero-page trim, hot-path env cache. eboot 7a8a495119102495, package ocarina-local-88054da-e97ebc. All new switches off by default. | - (in the text before) |
| T83 | bf1d66c | - | 0454-0477, eboot 6852dc61e1f93053, package ocarina-local-88054da-c14d29: Fritchii round 2+3 (pr700 v5.1 rollback, ASTC bounds, relocate v2 + guard, fbindex, churn, #880 unbacked, shadowmore, nopersp, tablecharge, gfx64ssbo, probeclamp, last_address flash fix, bank flags, list sync/skip, write marks, #641 wide affinity, EXP60 read handoff), Djihads80 range guard / channel ids / gather owners / frag barrier, Lichii #427 FB limits, #805 copy barrier. New switches off by default; EXP35 GWCOLLECT not built (review: do-not-test) | built 9 Nov 07:47; queue-t83 next |
| T82 | c473387 | - | 0451 Fritchii/Lichii #700 invalidation range, 0452 blit state, 0453 #805 DMA list pages (all off by default) | testing 9 Nov ~05:45: no-wait gameplay at the pond |
| T81b | dce1b6f | - | 0447 v2 (zstd capped at 32 MiB, buffers released, bad_alloc falls back), 0449 EDEN_UP_OOT_LOAD_WAIT, 0450 Lichii #957 | testing 9 Nov 04:20+ |
| T81 | (built, not run) | - | 0447 v1 Lichii PR 717 game-side CPU patches (native zstd, poll backoff, fast lookup) + PR 718 query banks | superseded by T81b: v1 zstd could pin up to 6x512 MiB and crash on bad_alloc |
| T80 | 3eb8e14 | - | 0446 query light + Occlusion Off (cLohan/Lichii PR 717) + query stats; headless GPU_PIN_EXCLUSIVE | testing 9 Nov 03:10+ |
| T79 | 73bcc6d | - | 0442 FSR spatial, 0443 blit edge clamp, 0444 Lichii #921, 0445 Lichii #918 | edge clamp removes the title white border; FSR spatial no fps |
| T78 | 4061e43 | - | 0441 EDEN_UP_FAST_DRAW_OOT_EXEMPT | fast draw correct, ~12% delta, no fps; top break 0x6c3 query reports |
| T77 | 0cd5389 | - | 0440 Lichii #885 NUP lazy decode (EDEN_UP_NUP_LAZY_DECODE) | title movie starts ~3 s sooner |
| T76 | 95f32de | - | 0439 EDEN_UP_OOT_FRONT_WAIT + EDEN_UP_UBO_SNAPSHOT | front-only wait: no flashes but no fps (front can't run ahead of back) |
| T75 | f1be698 | - | 0437 Lichii #910 memo null-image fix + 0438 fast-draw guards | fast draw no longer crashes; verify 0 mismatches, ~5% delta |
| T74b | 50a18d6 | - | 0436 rebased onto 0435; 0435 Lichii #858 fast-draw delta path and texture memo (EDEN_UP_FAST_DRAW, _VERIFY) and 0436 per-site drain counters (+ EDEN_U | (T74 rebuilt with 0436 rebased) |
| T74 | d5f359e | - | 0435 Lichii #858 fast-draw delta path and texture memo (EDEN_UP_FAST_DRAW, _VERIFY) and 0436 per-site drain counters (+ EDEN_UP_DRAIN_SKIP_SAME), off | fast draw crashed at title (SIGBUS); DMA snapshot correct but no fps |
| T73 | 62a20ef | - | Lichii #659/#809 movie feed fixes (EDEN_UP_VDEC_BUSY, EDEN_UP_MOVIE_CLOCK, EDEN_UP_FS_NO_THROTTLE, EDEN_UP_AM_THREADS), mist depth snap (EDEN_UP_OOT_M | title movie in sync (first 10 s 23.3 -> 10.0 s); memory groups stop TC out-of-margin |
| T72 | 01cc5b5 | - | 0427 GBB 9999 slow-frame breakdown (+ every-n-th-frame option) and 0428 Lichii #858 alias-sync and empty-draw skips (EDEN_UP_BACK_DRAW_CHEAP), off by | GBB frame breakdown: GPU threads wait on each other (17k drains/s) |
| T71 | 4f937d2 | - | 0426 Ocarina frame wait experiments: EDEN_UP_OOT_FRAME_SLACK (fence minus up to N increments, capped at a quarter of the frame) and EDEN_UP_OOT_FRAME_ | frame cap 30 + KEEP_PENDING=0: 17 fps pond, 0 flashes; walk 14.8 with some full-scene flashes |
| T70 | 2417f80 | - | GBB gist 9998 as 0425: used-pipeline list saved every 20 s with the 2-minute aging gate (EDEN_GBB_PIPELINE_SAVE_20S, off by default) | not summarised in the build list |
| T69 | e7b17e4 | - | 8 Nov upstream ports: Lichii DMA flags race (0414), heydemoura split first drain + bind on back (0415, 0416), Lichii fast poll + staging reuse (0418, | not summarised in the build list |
| T68 | afe1f64 | - | upstream v1.219.028 ReserveOver (viejunerd 723b67e): memory given back in one call, no FillReserve race | v1.219.028 ReserveOver; New Game OOM fixed with CRAM 256 (t66-c 4/4) |
| T67b | 3209e60 | - | clean-by-time patch keeps the CreateBuffer line the build reports refusals on | not summarised in the build list |
| T67 | 174b7f2 | - | memory cleanup by time and refusal eviction (both off by default) | not summarised in the build list |
| T66 | cc27039 | - | desync fix v3, readback wait v2 and the overwrite check log, all off by default | not summarised in the build list |
| T65 | 8806635 | - | bound transform feedback varyings (pond crash at 122 s), EDEN_NX2_READBACK_WAIT experiment (off by default) | not summarised in the build list |
| T64 | ea44e93 | - | command-stream desync fix after semaphore resumes (EDEN_NX2_DESYNC_FIX=1, Ocarina only, off by default) | not summarised in the build list |
| T63d | 891a72c | - | shader-pipeline and compute-barrier anchors follow the null-pointer-slot and indirect-order ports | not summarised in the build list |
| T63c | a58253b | - | hold the upstream mod-root guards (the front tree already has them) | not summarised in the build list |
| T63b | 6f97aff | - | hold the upstream idle spin (ours already spins), guard against junk depth addresses (pond desync crash at 87 s) | not summarised in the build list |
| T63 | 11d8bf1 | - | upstream Eglantine ports (Ocarina frame wait, movie pacing, null pointer slots, ...), Lichii list-async, RADV transfer split and GS sinks, all off by | not summarised in the build list |
| T62f | 8addc25 | - | the prepared draw pipeline stays in use next to the pipeline-once port | not summarised in the build list |
| T62e | 9ecc3da | - | GrowingBlackBeans gist ports: Frizti back-thread trio, 5 s fps line, snapshot order fix, stack sampler, freeze thread dump, all off by default | not summarised in the build list |
| T62d | fab5e32 | - | review fixes for 7 ProsperoEden ports, GrowingBlackBeans rupee freeze fix, null upload guard | not summarised in the build list |
| T62c | b7fe2c9 | - | guest flush-area lock keeps its spin after the CPU-read-skip port | not summarised in the build list |
| T62b | bb70020 | - | timer anchor follows the pipeline cache write-safety port | not summarised in the build list |
| T62 | 9a0f162 | - | 22 ProsperoEden ports (GC, pipeline cache, image pages, CPU write-ahead, ASTC, DMA read-ahead, register blocks), off by default | not summarised in the build list |
| T61 | 2895a39 | - | exploitizm stale-upload skip, Lichii #446 port corrected with #621, off by default | not summarised in the build list |
| T60 | 99cb1f6 | - | Fritchii v3/v4 ports (water flicker, DMA snapshot, fast semaphores and three more), all off by default | not summarised in the build list |
| T59 | 8d3664b | - | WAIT lines in the test pad script: the app watches its own frame before the next input | not summarised in the build list |
| T58 | a2d7721 | - | EDEN_NX2_AREA_EVICT frees idle images at an area load, off by default | not summarised in the build list |
| T57b | e562a04 | - | PlayTendoh ports rebased onto lead-mesh-12 and 13 | not summarised in the build list |
| T57 | a1d28b3 | - | PlayTendoh PS5 RADV ports (submit thread, wait knobs, stream copy, fence status), all off by default | not summarised in the build list |
| T56 | f5e7c39 | - | guest band v2, big image reserve for the door crash, Lichii 580/446/616 ports, all off by default | not summarised in the build list |
| T55 | 81d6a8a | - | EDEN_NX2_MASK_COMPONENTS masks colour channels a shader does not write, off by default | not summarised in the build list |
| T54 | 42a7b23 | - | EDEN_NX2_RADV_WAIT_REALTIME gives the RADV sync wait a realtime deadline, off by default | not summarised in the build list |
| T53 | ed1d093 | - | EDEN_TEST_SHOTS lossless test frames, EDEN_GUEST_BAND guest memory band, both off by default | not summarised in the build list |
| T52 | e032964 | - | Dynamic FPS divisor switch, parking keeps macro state, junk header guard, off by default | not summarised in the build list |
| T51 | branch local/T51, on f60f4fe | T49 | T49 plus RADV line after submit_lock, 20 s summary on the report thread | building |
| T50 | 82f9b35, branch local/T50 | - | NaN-safe min and max | no help with the dark flicker |
| T49 | f60f4fe, shipped as ocarina-test-1 | - | Workers, upload store, GPU timer, compose guard, late derefs | test build 1 |
| T48 | 58e0581, not pushed | - | lead-mesh-10, lone draw fixes | built, run |
| T47 | b7110ca, not pushed | - | Lone mesh draws as compute | leaves and plants back |
| T46 | 429483c, not pushed | - | Mesh census | showed the lone mesh pipelines |
| T45 | 2974a4e, not pushed | - | First-dungeon build | 33.7 min first-boss run |
| T44 | a0fe136, not pushed | T43 | T43 plus mesh as compute in the driver, stall dump, paired pointers, off by default | mesh draws ran as compute |
| T43 | 453cd8c, not pushed | T42 | T42 plus parse rule, fetch recheck, download guards, flash switches, cold memory port, JIT size switch, all off by default | built, run |
| T42 | local/mig020 (8fadf96), not pushed | T41 | T41 plus crash tracer, keep async decoded images, swap pack in place, all off by default | 25.2 fps scripted (run168). Flash fix found on it (switch FENCE_FLUSH_US=0). 664 s clean (run183). Hand run froze at 7 min (run182) |
| T41 | local/mig020, not pushed | - | All 201 patches decided on v1.219.020, mesh work included | built locally |
| T40 | local/mig020, not pushed | - | Best setup on viejunerd v1.219.020 | r1: 303 s, no crash, 24.2 fps, good picture |
| T39 | local/T30 (6b7d873), not pushed | - | Last build on the old base, whole patch stack | built locally |
| T38 | local/T30 (e52cf72), not pushed | T37 | T37 plus device addresses kept for mesh as compute | built locally |
| T37 | local/T30 (cdb695e), not pushed | T36 | T36 plus gfx-01 to 03 and guest-07, off by default | Longest hand run, 698 s (run162) |
| T36 | local/T30 (ccffbb7), not pushed | T35 | T35 plus upload cap, scratch release, clean upload regions, off by default | built locally |
| T35 | local/T30 tip (4b4fca8), not pushed | T34 | T34 plus first mesh draw through compute and fence after work, both off by default | built locally, not run yet |
| T34 | test/T34-fog-fix (94d6bb2) | T33 | T33 plus compute-only pointer tables (white-02), off by default | White wall gone with the old hacks off, run147 |
| T33 | test/T34-fog-fix (52f55e5) | T32 | T32 plus six switches, all off: ROBUST_BUFFERS, BLEND_ALWAYS, PLAIN_SAMPLER, MASK_UNWRITTEN, QUERY_WAIT_ONCE, WFI_BARRIER | built locally, not run yet |
| T32 | test/T32-real-upscaler (dfd8b54) | T31 | T31 plus PR 273 parts, source as drawn, skip overwritten uploads | Real upscaler at real speed, Vampinity's clip (17:33) |
| T31 | local/T30 tip, not pushed | T30 | T30 plus command end fail soft | built locally, not run yet |
| T30 | local/T30, not pushed | T29 | T29 plus memory report thread, invalidation filter, split publish batch | built locally, not run yet |
| T29 | local/T29, not pushed | T28 | T28 plus tables crash fix, guest memory patches, network barrier, lazy present, mesh step | built locally, not run yet |
| T28 | test/T28-upscaler-safe (675ce49) | T27 | T27 plus watched first network dispatches, output brightness log, AMD shader fixes | built locally, not run yet |
| T27 | test/T27-next (5dd7e98) | T26 | T26 plus small source fix, failed macro log, occlusion wait, background network build | built locally, not run yet |
| T26 | test/T26-small-source (af344b2) | T25 | T25 plus small source from the game's own image entries, draw trace | Normal mode with SQUARE: steady forest, 21 minutes, no crash (run91) |
| T25 | test/T25-square (310caf5) | T24 | T24 plus stand-in squares the packed frame (Lichii PR 143) | built locally, not run |
| T24 | test/T24-own-handles (fdd0273) | T23 | T23 plus stand-in copies the program's own read to its own store | built locally, not run yet |
| T23 | test/T23-size-trace (dc0a271) | T22 | T22 plus one trace line per change of image sizes and formats | First clean wide forest frames on native (run82, 480x270 or 960x540 image stretched) |
| T22 | test/T22-trace (d4aea88) | T21 | T21 plus upscale trace per program, handle list | built locally, not run |
| T21 | test/T21-steady-picture (7272ae9) | T20 | T20 plus steady stand-in for the upscale step | Handheld Max Resolution: black, world back near a hut, no white (run79) |
| T20 | test/T20-flashes (78de512) | T19 | T19 plus CAS fix, hang watch, query wait for missing reports | Mario Kart race start (run76), clean Zelda window (run75) |
| T19 | ocarina-next19 | T18 | T18 plus keep the drawn frame, single tensor program | built locally, not run yet |
| T18 | ocarina-next18 | - | Crash fixes, mesh as compute, fog, speed, Mario Kart | building |
| T17 | ocarina-next17 | - | No throwaway mesh builds, test tool, heap and mesh buffer savings | 423 s from Mido, huts and NPCs (run68) |
| T16 | ocarina-next16 | - | Texture cleanup on real memory, out-of-memory fallback | 461 s, Mido (run62) |
| T15 | ocarina-next15 | - | Heap fix; failed packaging, never ran | none |
| T14 | ocarina-next14 | - | Bigger pool, pointer tracking off | 333 s, Saria (run57) |
