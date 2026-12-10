# Phase 4, batch L5: lane 5's two store mixes (m, r) and a store control (s), the rules (DRAFT)

DRAFT, 5 Dec 2026, revised 6 Dec after a fresh-eyes review. Not frozen: it freezes on the user's OK, after the three
stores are built and proved (m and r done 6 Dec; s to build, amendment 2) and before
any batch folder is made; its sha1 then goes in every header. Lane 5's list and the three mixes were agreed with
Vampinity on D7 (3 Dec): "fine as a speed bet", and a mix that moves is split line by line before anything changes in
the play settings.

**Amendment 1 (6 Dec, before the freeze): p is dropped; the batch is m and r.** The pointers store was built and
complete (`prep_bc12360e`, 80,770 known, reused with 0 left), but both its proof starts failed the field walk the same
way: the steering lost the minimap arrow just after point 3 of line 57 (seen 10 of the first 12 looks, then 12 of 287
and 6 of 287; `steer_timeout` at 238 s; build-mp run8, proof-p2 run9), while the game ran on at a steady 18-19 fps.
These were the first starts ever with the three pointer lines out (the switch ledger: "off never run", a screen
risk). The only other arm that failed at this point in about 960 field starts also took out one always-on line
(L4B's h, dynamic fps, 4 of 4). So p changes what is on screen and can't be read on this route; its picture goes to
Vampinity's picture work, and its lines stay on. p's four places in the order become controls (below).

**Amendment 2 (6 Dec, before the freeze): a store control, s.** m's and r's stores were built at the title (1 own
record, Total Pipeline Count 1); ws2, the controls' store, was built in play (3 and 4). The store check (below) put
m's one proof start outside every RT control on five numbers, so a move against the controls could be the lines or
the build. s is the control env itself, unchanged, on its own store `l5-s`, built at the title from `rs1` exactly as
m's and r's were (`build-s.json`). s against the controls reads the store's build; **m and r are called against s**,
a store built the same way, so what is left is the lines. s has 8 starts, so 4 against s can pass the bar (4 v 4
can't: its floor is about 0.03). The batch grows to 32 starts.

**This is a test, not a removal.** Every line below stays on in the control and in the play settings whatever L5
finds; the play settings change only through Vampinity.

## Why
13 of the control's lines (plus `VMA_BLOCK_MIB`, asked for on D7 on 1 Dec) are in the shader store's name: taking one
out means a store of its own (lane 5 triage, 3 Dec, from T186's `TranslationSwitches`). Three mixes, one store each,
were planned (3 builds and 24 starts instead of 7 builds and 64 starts); p was dropped (amendment 1), so two are read. Mixes first, singles only for a mix that moves, as lane
4 did.

## The arms (each the control minus its lines, on its own store)
- **m, memory (6):** `EDEN_STREAM_RING_MIB=64`, `EDEN_TC_SCRATCH_KEEP_MIB=16`, `EDEN_NX2_TRANSCODE_KEEP_MIB=32`,
  `EDEN_GMMU_SPARSE=1`, `EDEN_PS5_LAZY_PRESENT=1`, `EDEN_VMA_BLOCK_MIB=8`. Out, each takes its default.
  `VMA_BLOCK_MIB=8` is a SWITCHES.md candidate from one T105 run (t105-b); nothing has tested taking it out.
- ~~**p, pointers (3)**~~ (dropped, amendment 1): `EDEN_NX2_TABLE_POOL_MIB=128`, `EDEN_NX2_PAIRED_POINTERS=1`, `EDEN_NX2_NATIVE_TABLES=1`.
  `PAIRED_POINTERS` came from a flash fix (patch 0247). p's three lines stay untested in L5: not quiet, only not read.
- **r, runtime (5):** `EDEN_NX2_RESNAPSHOT=0`, `EDEN_NX2_DOWNLOAD_GUARDS=0`, `EDEN_UP_FRITCHII_GRHAND=1`,
  `EDEN_NX2_TRANSCODE_THREADS=2`, `EDEN_NX2_PIPELINE_WORKERS=2`.
- **s, store control (0, amendment 2):** no line out. The control env on its own title-built store `l5-s`. Its store
  has ws2's name (`prep_5093ab9e`: no line in the name changes); its copy and its boot tell it apart.

`SOURCE_STAMP` and `CANONICAL_KEYS` are in no mix: both are explained from the code (the store's naming itself; without
the other no stored record matches). The five upscale-network lines are Vampinity's, with the picture work (6a).

## The stores (before the batch; not starts of the batch)
Each arm's store (m, r and s) is built on our console from the **recipe seed** `rs1` (ws2's recipe and launch note only: no store,
no driver cache), the way Vampinity built T191's and T221p's (#74):
1. **Set start 1:** the arm's env plus the set lines (`EDEN_UP_SHADER_SET=1`, `EDEN_UP_SHADER_SET_PREPASS=1`,
   `EDEN_UP_PREPASS_ALL_CORES=1`, `EDEN_UP_PREPASS_CACHE_WAIT_S=120`, `EDEN_UP_PREPASS_BACKGROUND_AFTER_S=600`,
   `EDEN_UP_SHADER_SET_PREPASS_MAX_S=8400`; none of them is in the store's name). The pass runs at the title and is
   cut at 8,400 s. The runner saves the caches as `l5-<arm>-1`.
2. **Set start 2:** the same env on `l5-<arm>-1`; it does what start 1 left (nothing, if start 1 finished). Saved as
   `l5-<arm>`.
3. **Proof start:** the arm's env alone on `l5-<arm>`, the field route, as a batch start. It must log the arm's store
   **reused**, with 0 left to prepare, no second store made, and the pass's record count. Its boot line (store id,
   known, own records, Total Pipeline Count) is that arm's **expected boot**, written into `L5-STORES.json` before
   the rules freeze. The proof start is not a batch start and isn't read.
A store whose pass ends PARTIAL after start 2, whose proof start doesn't reuse it, or whose proof start doesn't
complete the route, has no arm in L5: the rules are amended before freezing.

**The proved boots (6 Dec; also in `L5-STORES.json`, sha1 in the header at the freeze; the rules here are what count):**
- **m:** `prep_48fc9457`, reused, 80,770 known, 0 left, 1 own record, Total Pipeline Count 1 (build-mp run5).
- **r:** `prep_100f9ab6`, reused, 80,770 known, 0 left, 1 own record, Total Pipeline Count 1 (build-r run12).
- **s:** `prep_5093ab9e` (ws2's name, as expected), reused, 80,770 known, 0 left, 1 own record, Total Pipeline Count 1
  (build-s run15, 6 Dec 22:24; copy `l5-s`, 80,770 records, 755 MiB; set 1 stopped at the prepass time limit with
  39,236 keys, set 2 finished the other 41,534). Proved 7 Dec by `proof.py`, added with `--add`. Its counts (1, 1),
  not ws2's (3, 4), tell an s start from a control.

Both stores were built at the title only. Their boots show 1 own record and Total Pipeline Count 1, against ws2's 3
and 4 (from play). A store check before the freeze read the two proof starts against RT's 8 controls (one start
each, a hint only). m lay outside the controls on refusals (56 against 2-15), the block at the black, time under 16
MiB (194 against 12-48), the worst frame after the black and load length. r lay just outside on the block at the
black, the worst frame after the black, the field walk and the after-black window. See "What this can and can't see".

## The batch
Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f). Every start
restores its whole cache first (`--warm-copy`): controls from ws2, each arm start from its own `l5-<arm>`. The control
env is byte-identical to RT's. 32 starts in one sitting on the runner, 16 controls, 4 each of m and r and 8 of s, in
this order (amendment 2; was 24 starts, `C m C C r C C r C C m C C m C C r C C r C C m C`):

`C s C m C r C s C r C s C s C m s C r C m C s C m C s C s C r C`

Mean places: controls, m, r and s 16.5 each, so a drift over the night favours none; each half holds 2 m, 2 r and 4
s. It starts and ends on a control; never two of the same arm in a row, never m next to r. 16 arm starts among 16
controls that open and close the night force one pair of arm starts in a row: m then s, places 16 and 17. About 6.9 h. Batch B's amendments 2
and 3 apply; a control cut at the close counts (`CUT_CLOSE_OK`).

## What counts
- A control: the ws2 boot (80,770 known, 3 own records, Total Pipeline Count 4), completed and eligible in the scorer.
- An arm start: its own expected boot ("The proved boots" above), exactly, and completed. For s that boot is what
  tells it from a control (same env, same store name, other counts).
- **Proof the arm took:** heap.log's `EDEN_ENV` echo of the arm's first line in every control and in no start of that
  arm (and the env that ran checked against the folder's, as every batch). s has no line: its proof is its boot and
  the runner's note that it restored `l5-s`.
- **Fewer than 6 s starts count: m and r are held; rerun s starts first** (at the end). 4 against 6 floors at 1/210,
  about 0.005; 4 against 5 (0.008) sits too near the bar once ties come in.
- **Fewer than 13 eligible controls: rerun controls first, or the batch is called short.** (Amendment 1; was 10 of 12.)
- As every batch since B: a start without the whole-cache restore, or in the FAST state, doesn't count and is rerun at
  the end; a hang stops the runner and is rerun at the end; a crash in an arm is a result and isn't rerun.
- **A route stop** (a `steer_timeout` or `wait_timeout`): in an arm start while the controls around it complete, it is a
  result, read like a crash: the arm "changes what is on screen", isn't read on the numbers, and goes to Vampinity's
  picture work (as p, amendment 1). The same stop in a control, or in every start (a wrong save, as RT's sitting 1),
  doesn't count, and the start is rerun at the end.
- **After a stop mid-batch** (a hang, a wrong env, FAST, an app mounted from elsewhere): the rest runs in order with
  `make-plan.py PKG k 32`, reruns appended at the end. After a console restart, wait about 2 h first (the restart gate
  misses). A second sitting counts as the same batch only if the control env, the stores and the route are unchanged.
- **The Stop rule** (two crashes in one arm) is a desk call: the runner doesn't skip an arm's later starts. Any starts
  that do run after it are read as further crash results.

## Numbers: seven
The six of every field batch (scorer 10), and the seventh from RT's rules: the median worst frame of the 5 s windows
after the black (`batch_kit.py` `awin`). Reported, not tested: fps and back busy after the black (per arm, as ranges),
distinct failed image shapes. A number with fewer than 4 readable arm starts is reported, not tested.

## The calls (two-sided permutation, p < 0.01 on any of the seven, either direction; amendment 2)
- **s against the controls** (8 against 13-16): the store's build. Floor far under the bar (1 in 735,471 splits at
  16). **s moved** means a store built at the title boots differently from ws2 on this route: a finding of its own,
  reported on D2, with no change to anything.
- **m and r against s** (4 against 6-8): the lines. With 8 s starts the smallest p is 1/495, about 0.002; with 6,
  1/210. **m or r against the controls** is printed beside it as the lines and the store together: reported, not
  tested.
Ties (the refusal count caps near 32) can raise the floor on that number.
- **Moved:** a crash in m or r when neither a control nor s crashed, or p < 0.01 against s on any of the seven. **A
  moved mix is split line by line** (a single per line, each on its own title-built store, with a store control again),
  frozen before its first start. Nothing changes in the play settings on a mix result. A crash in s when no control
  crashed is "s moved", and m and r are read with it.
- **Retries moved, not memory moved** (as 9B, and as the kit prints it): refusals are the only number that moved, and
  the distinct failed shapes didn't.
- **Quiet:** not moved against s. Each of its lines is "quiet in the mix (L5)" in SWITCHES.md.
- **Hold:** fewer than 4 arm starts count and it isn't moved; for m and r, also fewer than 6 s starts. **Stop:** two
  crashes in one arm end that arm (in s: m and r are then held, and read against the controls only as reported).

Chance: on identical controls the kit called a move on some number in 4.8% of 4-v-8 arms with the seven (RT's rules),
the very shape of m and r against s. Three tested comparisons (s, m, r) raise that to at most about 14% for the batch
(amendment 2; amendment 1 had two, about 10%). With 16 controls the rate is likely lower than the 4-v-8 figure; it isn't recomputed (the kit's `aa` reads
the six, not the seven). A false move costs a split, never a change in the play settings.

## Expected, written before start 1 (inferred, not measured)
- **m:** the likeliest to move (Vampinity's guess too). Out, the stream ring, scratch keep and transcode keep take
  their larger defaults, and block size 8 goes; most likely the room at the black and the time under 16 MiB move.
  Direction not predicted.
- ~~**p:** quiet on the numbers, more likely than not.~~ Dropped (amendment 1): not read.
- **r:** quiet or slower: out, the pipeline and transcode workers take their defaults, and `RESNAPSHOT` and
  `DOWNLOAD_GUARDS` turn on.
- **s:** more likely than not moved against the controls, slower: m's proof start was outside the controls on load
  length and the worst frame after the black, r's on the worst frame after the black, and the build is what they
  share. Then m and r against s are quieter than against the controls.

## What this can and can't see
The gate load on this route, handheld, from a warm start of each arm's own store, through the field walk and the
minutes after the black. **Not the picture:** a quiet m or r is "quiet on the numbers"; neither was looked at for the picture.
**The store's build, now seen** (amendment 2): s against the controls reads it, and m and r are called against s,
built the same way. Still not seen: a line that acts only on a store built in play (s and the arms are all
title-built), or the build's own run-to-run spread beyond one store per arm. Not long play, docked play, another firmware, or how long a store takes to build in play
(each arm boots a finished store).
