# Green Hat Boy: project overview

Read this first in any new session, then `MEASURING.md` (the rules everyone follows), `TECHNICAL.md`
(how things work), then `CURRENT.md` (where the newest brief is). This file changes rarely. The brief
changes every session.

> ## Where the project is, 15 Nov 2026
>
> **The first alpha shipped** (Vampinity's T186 with play settings v4.0) and **we are putting our own
> new patches on hold.** Not because anything is broken, but because we cannot currently compare two runs: three
> people, three builds, three envs, two firmwares, and no way to tell whether a change made something
> worse. Until the measuring is in place, fixing one more bug does not move the project.
>
> **What replaces it, agreed between the three of us:** one control, controlled routes, one scorer, one
> regression gate (`MEASURING.md`). Much of it already exists, split between people. **The agreement
> was made in chat and is not in the repo yet** — writing it down is the first task. Then back to the dashed boxes on the coverage map with something that can settle
> them.
>
> The map of what we can and cannot see is `drafts/img/topsight.svg`.

## What the project is

**Green Hat Boy (GHB)** is a small group effort to make *The Legend of Zelda: Ocarina of Time* (the Switch 2
release) playable on a **base PS5**. The PS5 runs it through **EglantinePS5**, a port of the Eden Switch
emulator to the PS5 as homebrew.

The console is a base PS5 on firmware 13.60, played in Handheld mode at 1x resolution. Everyone uses their
own dumps and keys only.

## The people

| Who | Role |
|---|---|
| **GrowingBlackBeans** (the user's GitHub name) | Measurement and analysis: the frame anatomy, the log toolkit (STK), scripted routes, `gbb` builds |
| **Vampinity** | Owns the GHB repo and the `Vampinity/Eglantine-PS5-` fork; makes the numbered **T-builds** (T134 … T185); memory, loads, flashes |
| **waveydude** | Makes **W-builds** (W-10 … W-33); the two-frame guard, driver-cache stalls, fragmentation, long play sessions. **No longer on the project (the user, 8 Dec).** He had stepped back quietly about 1 Dec; batch D (#53) was his last run, and its G confirm and his phase 4 share are ours. His builds, findings and runs stay in GHB and keep his credit; his leads and lead roles are open |
| **viejunerd** | Upstream maintainer of `viejunerd/Eglantine-PS5-`; little contact since 12 Nov |

The group worked in upstream issue viejunerd/Eglantine-PS5- **#21** until 12 Nov, then moved to the
**GreenHatBoy** repo: https://github.com/Vampinity/GreenHatBoy.

- **Discussion #2**, "Who is working on what": one line per job, posted when it's done.
- **Discussion #5**, "What is the game actually asking for?": the anatomy programmes. Each new programme has
  its own discussion: **#6** hitches, **#7** the memory wall, **#8** flashes and crashes.
- **Discussion #9**, "One way of working for all three of us (proposal)", 15 Nov: our proposal to share
  this folder layout and session routine. The files are in GHB `docs/GrowingBlackBeans/workflow-proposal.md`
  and `tools/GrowingBlackBeans/skills/`. If it's agreed, it moves to `docs/WORKFLOW.md`, and this folder
  should then follow that shared version.

## The goal

**A played session that is smooth, survives, and looks right.** Concretely:
- a steady 30 fps (33.3 ms a frame), first on the Kokiri route, then beyond;
- no long hitches;
- no out-of-memory crashes at area loads;
- no flashes.

### The four anatomy programmes

The project works by **anatomy**, not bug-hunting. For each problem domain we ask:
- what the game asks for;
- what each stage of the emulator spends supplying it;
- what one unit costs;
- what the budget allows.

Decision rules are written down before measuring. The programmes are **communal**: each has a lead to keep
it moving, and everyone contributes design, tools and runs. They were proposed on D5 on 14 Nov, comment 19624265.

| Programme | Lead | Unit | Where it stands |
|---|---|---|---|
| **Frame time** | GrowingBlackBeans | ms per frame at fixed standing stops | Kokiri measured in depth. Phase 2 (the next limit after the back thread, other areas) is under way |
| **Hitches** | open (was waveydude's) | ms of hitch per minute, by cause | Proposed 14 Nov |
| **Memory wall** | Vampinity (fragmentation was waveydude's; open) | MiB by holder and the largest free block at each area load | Proposed 14 Nov; a lot is already known |
| **Flashes and crashes** | Vampinity (flashes); crashes open (was waveydude's) | flashes per minute from capture video; crashes per hour, by kind | Proposed 14 Nov |

Every fix is judged on all four numbers: fps, hitch ms per minute, the largest free block, and flashes per
minute. Many fixes move a problem from one programme to another.

## What we know so far (frame time, Kokiri)

- **The game's demand is its own.** The emulator passes on 0.73-0.86 of what the game submits, so it
  doesn't inflate anything. That's 11.6k-14.5k draws a frame.
- **The back thread costs about 0.22 µs per "ring word"** (a register write the front passes it), flat across
  every group of runs. So its time follows how much state the game sends. *(Corrected 4 Dec: this line used to
  give a frame-time model of 10.2 ms + 0.195 ms per 1,000 ring words. That fitted total frame time from when
  frames ran ahead, not the back's cost, and it underpredicts today's field frame by 24 ms. Primer, chapter 05.)*
- **The back thread** (the emulator thread that turns the game's GPU commands into real GPU work) is the
  bottleneck at three of the four Kokiri stops. The game's own CPU sets the pace at the fourth.
- **Heavy places are heavy because each draw carries more words** (more textures and buffers bound per draw),
  not because each word costs more. *(Corrected 4 Dec: this line used to say each draw costs more, 0.67 → 1.51
  µs. That was taken with a timer that itself costs 25%, so it only holds as a ratio, about 2.3×.)* That points at
  the back's Configure step. On the field walk the back is busy ~30 ms of a ~54 ms frame (~55%), and the PS5's GPU
  ~30 ms; after the black ~37 and ~41 ms of a ~71 ms frame. *(Corrected 4 Dec from the corpus read, 466 alpha runs: this
  line used to give the after-the-black numbers for the walk.)* Under the alpha's full frame wait the two take turns,
  so the frame is close to their sum: a cheaper back helps, and so does letting frames overlap.
- **A scripted route** (the test harness walks Link to the stops) repeats to about 2% a start, against up to
  10% by hand. It's the measuring rig for everything.

The newest numbers, plans and open questions are always in the latest brief: `CURRENT.md` → `sessions/…/BRIEF.md`.

## How we work

- **The measurement regime (`MEASURING.md`) comes first.** One control, controlled routes (four
  scopes), one scorer, one
  gate, with a test changing exactly one line. **Agreed 15 Nov between the three of us, in chat.** The
  written record (D9) covers only the decision rules, scripted places, the four numbers and the
  privacy rules, so the rest still has to be posted. Folders, build names and session routines stay
  each person's own.
- **The run contract (16 Nov): share the run, not the workspace.** One run folder, conditions derived from
  the logs (never typed), cold and warm as two controls, one scorer (`tools/stk/`, waveydude's), and a
  comparison key for the gate. Written up as GHB `docs/RUN-CONTRACT.md` in PR #11; waveydude agreed,
  Vampinity to review. Our control starts follow `CONTROL-RUN-STEPS.md` (direct boot, `test-quit`).
- **A `develop` branch with pull requests for build changes**, agreed in chat, not yet set up. Today
  everything goes to `main`.
- **Sessions.** Start with `/ghb-session open` (reads `CURRENT.md` and the brief). End with
  `/ghb-session close`: it files the day into `sessions/YYYY-MM-DD/`, runs a review, and writes the next brief.
- **The standing rule** (`~/Desktop/CLAUDE.md`). Before any build, patch or job over an hour:
  1. fetch GHB;
  2. read `AGENTS.md`;
  3. search everyone's docs, patches and branches for overlap;
  4. tell the user what already exists.

  Afterwards, remind the user to add a line to D2 and put the result in their docs folder.
- **Check existing measurements first.** Our worst detours came from building a counter that already existed
  in the tree, or from never reading logs we already had.
- **Claims about the game come from the whole corpus, through the STK (the user, 4 Dec).** "Where the frame
  goes", "what limits fps", "what the GPU spends": these are corpus reads, made over every set of logs, local and
  in GHB, de-duplicated, with the STK's tools. They are never made from one batch, and never from hand-read logs. A
  batch read answers only its own frozen question. Until a corpus read is done, a batch finding is "in this batch".
  Procedure: TECHNICAL.md §5, "Corpus reads". What we currently know lives in `EVALUATION/CURRENT.md`, kept by the
  evaluation pipeline (`EVALUATION/README.md`): a full cycle per phase, and a delta entry for every batch.
- **Evidence over narrative.** Numbers and run ids on every claim. Retract mistakes openly; we post
  corrections on GHB.
- **Noise.** Fps varies by about ±1 between runs of the same setup. A verdict needs 4 runs a side.
  Instruments cost time (some 2%, some 25%), so never compare fps from a profiled run with a clean one.
- **Posting and pushing need the user's OK, every time,** unless the user's own message says to.
- **Privacy:** never publish the user's real name or email, local paths, console user numbers
  Never post the user's Discord handle. **Spoilers, decided 16 Nov:** the opening area may be named —
  it is in the game's own marketing, it is where every route starts, and it is already in 209 public
  index rows and the steer tool's own name. Anything past the first load is "a later area". Briefs, transcripts and `sessions/` stay local.
- **The user is new to much of the jargon:** explain in plain words and visualize breakdowns.

## Where things stand (16 November 2026)

The first alpha shipped, and the project went into a **code freeze** — no new patches, test builds or
fixes, with one exception: tests that are already built and only measure, as one-line changes from the
control.

> **The freeze narrowed on 16 Nov.** Vampinity said in chat that he has changed his mind: *"The alpha
> stays frozen as our base, but I'm keeping my own builds and tests going with everything new off by
> default, starting with the switches that never got tested."* So what is frozen is the **base**, not
> everyone's work. Our own pause on new patches is now our choice rather than a shared rule, and the
> reason for it is unchanged: we still cannot compare two runs.

**The base is settled:** T186 with the v4.0 settings file from the release zip. All three of us have
agreed **one control, controlled routes, one scorer** — in chat, and still nowhere in the repo. The **gate** is
the one rule nobody has explicitly agreed to.

> **17 Nov:** it is agreed now, for the base. waveydude said yes on 16 Nov (on a same-store condition),
> and Vampinity on the night of 16 Nov: *"fine by me as a principle for the shared base, but it doesn't
> apply to my own test builds"* — details at the sync. **The order of work changed the same night:** cold
> controls first across **five scopes** (the baseline, Kokiri, the field, the area after the field, a later
> area — the baseline had been left out of the count of four), and the **warm arm is tabled**.
> **waveydude took the later-area scope** (he scripts its route). Our control stays the alpha release
> eboot with `env-control/env.txt`; its one changed line (swap-ahead 2048 instead of the zip's 12288) now
> has evidence behind it: at 12288 the baseline route lost the house door 3 starts of 3.

**Four measurement programmes**, each with a lead and a coverage map:

| Programme | Lead | Its question |
|---|---|---|
| Frame time | **us** | where a frame's time goes, and what one unit of it costs |
| Hitches | @waveydude | where the long frames are, and what makes them |
| The memory wall | @Vampinity | who holds the pool at each transition, and how fragmented it is |
| Flashes and crashes | @Vampinity / @waveydude | what the screen shows, and how a session dies |

**Consoles and firmware:** we are on 13.60, Vampinity on 12.40, and **waveydude has two — 13.60 and
9.40**. He has *measured* the alpha's stock settings on both, same build and route: the medians are
identical (18.6) and **13.60 is the steadier of the two in the tails** (P10 2.86 vs 1.66, worst frame
6.71 s vs 18.62 s). So firmware is not something anyone has to move for — but note that the alpha
release itself is tested on 12.40 only and prescribes `EDEN_GUEST_SWAP_AHEAD_MIB=2048` instead of 12288
for 13.x, which is the one line our control env changes. One start a side, so by our own noise rule
these are figures, not verdicts.

## Words you'll meet

| Word | Meaning |
|---|---|
| **env / `env.txt`** | The list of `EDEN_…` switches the emulator reads at boot. Every run has one. "Everyday" = the user's normal play settings |
| **switch** | One `EDEN_…=value` line. Most are off by default. **Live switches** can be flipped during a run on a schedule |
| **T-build / W-build / gbb build** | Vampinity's, waveydude's and our builds. Ours are named `t<base>-gbb<N>` (e.g. `t134-gbb9` = T134 + our patches, build 9) |
| **GPFIFO** | Where the game hands its GPU commands to the emulator: the demand boundary |
| **front / back thread** | The emulator's two GPU threads. The front reads the game's commands, and the back turns them into Vulkan work |
| **ring words** | Units of command work passed from the front to the back; our main demand measure |
| **frame ahead** | Letting the game start the next frame before the GPU finishes this one: faster, but a source of flashes |
| **copy guard / read sync** | Ways of protecting per-frame data while frames overlap. Read sync is clean but costs about 7 fps |
| **stops A-D** | The four fixed standing places on the Kokiri route (`STOPS.md`) |
| **STEER / test harness** | The emulator's built-in script runner that walks Link by the minimap |
| **STK / eglog** | Our log toolkit (`gbb-tools/eglog/`) |
| **the memory wall** | Running out of the 12,352 MiB pool at area loads. Mostly fragmentation: the largest free block, not the total |
| **hitch** | One long frame (100 ms or more), or a stretch of them |

## Where to read more

- `TECHNICAL.md`: builds, runs, envs, the toolkit, GHB, paths.
- `CURRENT.md` → the latest brief and review.
- `SESSIONS.md`: one line per session.
- `STOPS.md` and `SCRIPTED-ROUTE-PLAN.md`: the measuring places and the route.
- In GHB:
  - `docs/GrowingBlackBeans/` (anatomy close-out, memory wall census, roadmap drafts);
  - `docs/Vampinity/` (`BUILDS.md`, `SWITCHES.md`, `findings/`);
  - `docs/waveydude/`.

## Update, 17 Nov 2026

- **The gate is closed** (agreed by all three): it covers changes to `main` (the base, the alpha, the control); each
  person's own test builds follow their own rules. Vampinity's T19x builds stay on his console until a "how a new
  base gets made" step exists (his proposal, after phase 5).
- **Merging:** equal rights for all three. Every change into `main` is a PR with one approval from Vampinity the same
  day, then the author merges. He guards only that every commit is looked at, for names and ids.
- **Phase 0 is met; cold floors exist in four of five scopes** (the later area is waveydude's route). The phase 4
  leads, tabled: memory after the field (0–2 MiB, fragmentation), the two-speed baseline village, and the control's
  67 unverdicted switches in four bundles.

## Update, 18 Nov 2026

- **The order of priorities, agreed (the user and Vampinity, in chat): stable, then fast, then smooth** (memory, then
  fps, then hitches). All three, plus the picture (flashes, missing things), are measured on every start; the order
  only decides what gets optimized first. **Stability and the picture are the gate, not the queue:** a speed gain
  that hurts neither (keep-pass + park wait, +8 fps in the field on Vampinity's T19x) does not wait behind the memory
  work. Record: `sessions/2026-11-18/regime-priority-18nov.md`; MEASURING.md and GHB's copy still to follow.
- **All five scopes have routes** (the later area since 18 Nov: a village lap). The later area's first eligible
  cold start is runLV2; three more make its floor, then the warm store.
- **One name per person in every project doc:** Vampinity and waveydude (the user's decision, 18 Nov).


## Update, 19 Nov 2026

- **Every scope has cold and warm floors.** Warm cuts the worst frame to about 4 s everywhere and lifts the walking
  windows (field walk +5.5, village lap +10.5 fps) but not the standing ones; the memory wall past the field doesn't
  move.
- **Phase 4 (explain the control) is split:** Vampinity's side takes it docked, and turns on switches that never ran;
  we take it handheld, explaining the control's lines that are on. He shares his switch ledger and grouped-screen
  method; keep-pass (T195+) is his side's.
- **GHB `main` carries nothing derived from the game's picture** (takedowns, 19 Nov).
- Dropped: field route v2, the village v3 ending, waveydude's descent route (WD). The flash-counter run waits for
  waveydude's branch to reach a base.

## Update, 22 Nov 2026

- **Phase 4 is memory first** (the user): R × C (confirmed today), the desk lane, then batches A and B of the control's
  memory lines; everything else is decided after batch B. Vampinity approved the split.
- **The swapper's result so far:** it carries the big load; pressure pack keeps ~300 MiB more room on arrival; pack on
  refusal and reclaim cover for each other (both out, more failed requests; fps the same).
- **Automating the starts** is its own programme, in its own session: design and checklist only so far. Vampinity's
  runner is draft PR #38, to build on rather than rewrite. No session of ours touches the console or the home network.
- **waveydude's newest lead** is the depth-feedback fix (GPU work in town about halved, fps a lead); not in any shared build.


## Update, 25 Nov 2026

- **Phase 4's split changed:** Vampinity handed batch C (four memory parts and the waits probe) to us; it ran on our
  console on Vampinity's runner (PR 38), which now runs whole batches unattended from a Pi cabled to the console.
  **Batch D (the waits the probe found: guest-write, block wait trim, JIT commit) is Vampinity's** (the user, 25 Nov).
  Lanes 4 and 5 stay theirs. Lane 7 is decided (9 lines re-opened as batch L7, ours).
- **First phase 4 lines that move:** the drain (A, AS) and, once, the table reserve (C), which wants a repeat.
## Update, 26 Nov 2026

- **L7's second sitting was void** (the app read an old env.txt after a build swap); 6 of 28 counted, the redo runs
  overnight. Guards since: the runner stops at a start that didn't take its env, and imports refuse one.
- **Two more batches of ours are frozen and built:** CR (batch C's table reserve repeated alone) and L6 (lane 6c, the
  kernel resource cap, which acts from boot). Order: L7 redo, CR, L6.
- **Lane 6a needs Vampinity:** 8 of its 10 picture lines change the shader store, so they need a store per arm and
  captures (his flash programme, his lane 5's stores). Batch D is his, on Friday.

## Update, 30 Nov 2026

- **Lane 4 is ours** (Vampinity agreed, 29 Nov). Its two mixes are read (PR #54): thread placement carries about
  1.3-1.4 fps of the control on the field walk, the unpacked-file cache cap about 200 MiB at the black, and five lane 4
  units were removed twice with no harm seen. Nine units moved in both mixes; eight run alone the night of 30 Nov (L4S).
- **Two control lines now carry speed** (the JIT set, about 1.1 fps; placement) and **two carry memory with a size**
  (reserve 256, the unpacked-file cache cap, about 200 MiB each).
- **How the field-walk frame is spent (corpus read, 4 Dec, 466 alpha runs; replaces Fable's 30 Nov figures, which were
  after the black):** about 54 ms, a relay of the game (about 11 ms), the back thread (about 30 ms busy) and the PS5's
  GPU (about 30 ms busy, 55%); the front waits on the back about 19 ms. After the black: 71 ms, 16 / 37 / 41.
  `sessions/2026-12-04/corpus/COMPARISON.md`.
  No stage is saturated. "Fence wait" in our reports is a guest syncpoint the back raises, not a host-GPU wait.
- **The alpha stays installed through phase 4** (the user): no experimental builds until the phase is done.

## Update, 8 Dec 2026

- **waveydude is no longer on the project** (the user). His builds, runs, findings and the scorer he wrote stay in GHB
  and keep his credit. The lead roles he held (hitches; fragmentation in the memory wall; the crash side of flashes and
  crashes) are open. His leads (the refusal fit, in-place packing, the depth-feedback recheck, the zero-depth clear) are
  in the architecture register without an owner of his.
- **A desk architecture review** (`drafts/architecture-review.html`, published privately; register in
  `drafts/architecture-register.md`): nothing new is built until the post-alpha roadmap (phases 0-6) is done.
