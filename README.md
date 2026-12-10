# PS5S2

**A Switch 2 emulator for the base PS5, measured one change at a time.**

PS5S2 carries on the work of [Green Hat Boy](https://github.com/Vampinity/GreenHatBoy) (GHB) and keeps its full
history. It adds GrowingBlackBeans' measuring tools, docs and builds. The emulator was **EglantinePS5**, a PS5 port
of the Eden Switch emulator, run as homebrew; now, it's **PS5S2**.

> [!IMPORTANT]
> **Unofficial and experimental. No game is included here, and none is linked.** This repository holds emulator work,
> tools and test logs: no game files, no keys, no firmware, no shader caches, no saves, and nothing cut from any game's
> picture. You need your own legally obtained copies of the games you play. Not affiliated with or endorsed by
> Nintendo, Sony, the Eglantine team or the Eden team. It is free, and it is not for sale.

## The project

PS5S2 is about Switch 2 games on a base PS5 (firmware 13.60, handheld, 1x). The aim for each game is **a played
session that is smooth, survives, and looks right**:
- a steady 30 fps (33.3 ms a frame) **without frame-generation**;
- no long hitches;
- no out-of-memory crashes at area loads;
- no flashes.

The work goes by **anatomy, not bug-hunting**. For each problem we ask what a game asks for, what each stage of the
emulator spends supplying it, and what the budget allows. Each decision rule is written down before the measuring. Every
change is judged on four numbers at once: fps, hitch time a minute, the largest free memory block, and flashes a minute.
A fix often moves a problem from one of them to another.

The measuring regime isn't tied to one game: one control, scripted routes, one scorer, one regression gate
([`docs/MEASURING.md`](docs/MEASURING.md)). A new game gets its own routes, its own control starts and its own noise
floors. The emulator changes are judged on all of them.

## The games

| Round | Game | State |
|---|---|---|
| 1 | **Ocarina of Time** (the Switch 2 release) | **in progress**: the first alpha shipped; the regime is built on it; alpha v2 is next |
| 2 | **Pokopia** | after Ocarina of Time holds a steady 30 fps |
| 2 | **Orbitals** | after Ocarina of Time holds a steady 30 fps |
| 2 | **Donkey Kong Bananza** | after Ocarina of Time holds a steady 30 fps |

Round 2 starts by measuring, not fixing. For each game:
- scripted routes over its opening;
- control starts on the current base, and its floors;
- a first anatomy read: where its frame goes, and where its memory runs out.

Only then does any change for it go through the gate, and a change for one game is also checked against the others.

## Where it stands (10 December 2026): Ocarina of Time

**The first alpha shipped on 15 November**: GHB's build T186 with play settings v4.0
([alpha-t186 in GHB's Releases](https://github.com/Vampinity/GreenHatBoy/releases/tag/alpha-t186)). It runs from a new
game through the opening area and out into the field. The area after the field runs, but slowly, and it can crash at
the loading pause into it.

What the alpha does, measured over about 480 scripted starts on 13.60, handheld, with a warm shader store:

| Place | Speed | Smooth | Stable |
|---|---|---|---|
| Standing in the opening area | 18-30 fps | even: no 100 ms frames | hundreds of MiB free |
| Walking the field | 18.4 fps (54 ms) | about 30% of 5 s windows have a spike, at fixed spots | safe |
| The load at the end of the field | about 21 s | worst frame about 1.8 s | **the danger point**: the largest free block falls from about 1.2 GB to 0 |
| After that load | 14 fps (71 ms) | a rough first minute, then even | at the memory wall for the rest of the run |

The frame is a relay: the game's CPU, then the emulator's graphics thread, then the PS5's GPU, mostly taking turns.
No single stage is saturated. After the load, the GPU alone is over the 30 fps budget.

<p align="center"><img src="docs/img/ps5s2/frame-relay.svg" width="100%" alt="The frame relay: the game's CPU, the graphics thread's front and back, and the PS5's GPU, with milliseconds a frame on the field walk and after the load, against the 33.3 ms budget"></p>

**Since the alpha, no new patches go in until we can measure what a change does.** With three people, three builds,
three envs and two firmwares, we couldn't tell whether a change made things worse. So the work since has been the
measuring itself. Since 10 December, a result counts only if it ran on the alpha's own build and the control env
(MEASURING.md §1a, checked by `tools/stk/base_check.py`).

## The roadmap

<p align="center"><img src="docs/img/ps5s2/roadmap.svg" width="100%" alt="The roadmap: phases 0 to 6, each with its goal and what it means, and its main pieces of work coloured done, in progress or not started"></p>

Seven phases, built on round 1's game. Each one ends on a condition, not a date. Round 2's games reuse the regime
and start at phase 3 (make the control real) for each game.

| Phase | Goal | State |
|---|---|---|
| 0. Secure what exists | Nothing can be lost to one command | **met** |
| 1. Read what we already have | Every run scored, the report published | **met** |
| 2. Write the rules down | Rules and the score row in the repo | **met** |
| 3. Make the control real | The control is stable | **met** |
| 4. Explain the control | No control switch unexplained | **in progress**: 8 of 13 items done, 5 in progress |
| 5. Build the gate | The gate is live; the freeze ends | **nearly**: 6 of 7 items done |
| 6. Finish the regime | Every box has a number | **started**: 1 of 10 items done, 6 in progress |

### Phase 4: explain the control
The alpha's settings file has 172 lines. Phase 4 asks which of them do anything on Ocarina of Time, a batch at a time, each
line tested on and off against the control on a scripted route. The lines are grouped into **lanes**, by how they have
to be tested. Lines in the same lane are tested the same way: a desk read, a batch on the control's own shader store, a
store of their own, or a route other than the field.

<p align="center"><img src="docs/img/ps5s2/phase4-lanes.svg" width="100%" alt="Phase 4's lanes 0 to 9: what each lane tested and found, and every settings line in it"></p>

- **Done:**
  - lanes 0 to 4 and lane 7: 144 of the 172 lines are explained;
  - every quiet line taken out at once, handheld: still quiet, except the memory report thread, which was then confirmed
    on its own;
  - where a frame's time goes, read over the whole corpus: 2,012 runs, two independent reads that agree.
- **Running now: lane 5, one line at a time.** Each of these lines is part of the shader store's name, so each needs a
  store of its own, built and checked before its test, and is compared with a store built the same way with nothing
  taken out.
  - Quiet: `EDEN_STREAM_RING_MIB`, `EDEN_TC_SCRATCH_KEEP_MIB`, `EDEN_NX2_TRANSCODE_KEEP_MIB`, `EDEN_GMMU_SPARSE`.
  - **Moved: `EDEN_PS5_LAZY_PRESENT`.** With it off, the big load at the end of the field takes about 10 s longer, and
    free memory sits under 16 MiB two to four times as long. So it stays on.
  - Next: `EDEN_VMA_BLOCK_MIB`, `EDEN_NX2_RESNAPSHOT` and `EDEN_NX2_DOWNLOAD_GUARDS` on 10 December;
    `EDEN_UP_FRITCHII_GRHAND`, `EDEN_NX2_TRANSCODE_THREADS` and `EDEN_NX2_PIPELINE_WORKERS` on 11 December.
- **Next:**
  - every quiet line taken out at once, **docked** (14 December). Docked, the first try moved the field walk, so it is
    split in two to find which half did it;
  - the **memory-refusal fit**: waveydude's model of when the PS5 refuses the emulator's memory requests, run on the
    alpha (16 December);
  - a **measure-only build** that adds readers for the gaps the architecture review found.
- **Phase 4 met, our side: about 20 December.** Some items ran off the control base and are being redone on it before
  they count.

### Phase 5: build the gate
The gate is how a change to the shared base is judged: noise floors from identical controls, a permutation test, and
four stages (stable, picture, fast, smooth). Floors exist for all five routes, cold and warm, and the scorer, the store
checks and the memory readers are in. **Left:**
- the picture stage. The flash counter is tested on the alpha, but it isn't in the shared base yet;
- an agreed definition of "live";
- the first real change through the gate.

### Phase 6: finish the regime
The **coverage map** has one box per thing that decides whether a game is good to play: frame time, hitches,
memory at each load, flashes, crashes, audio, input lag. Phase 6 ends when every box has a number from a tool that
repeats, not a guess.

<p align="center"><img src="docs/img/ps5s2/phase6-coverage.svg" width="100%" alt="Phase 6's coverage map: every box with what it measures and whether it has a number, in progress or not started"></p>

**In:**
- all five scripted routes;
- unattended starts on a runner;
- the evaluation pipeline and its living report;
- an architecture review: 14 rows, 7 candidate changes, each with what proves it and what kills it;
- a measure-only instruments build (a186-gbb5).

**Left:**
- capture in every start, and a flash counter everyone uses;
- audio dropouts and input lag;
- a hitch trace on the control;
- frame-ahead with a narrow guard;
- the memory-bank skip on the control.

## The timeline to alpha v2

**Alpha v2 is the first new release built under the regime**, for Ocarina of Time: candidate changes from the architecture review, each one
through the gate and judged on all four numbers. Its order:
1. **Phase 4 met.** Our side: about 20 December.
2. **Phase 5: the gate live, and the freeze ends.** One stage and one decision left.
3. **Phase 6 far enough to judge a change**, at minimum the hitch trace and a flash count on the control.
4. **The candidates, one at a time**, then a release.

**Estimate (10 December): alpha v2 about the end of January 2027.** The range runs from about 20 January to
mid-February.

```mermaid
gantt
    title The road to alpha v2 (estimated, 10 December 2026)
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Phases
    Phase 4 met (lane 5, 9CF, RF)        :p4, 2026-12-10, 2026-12-20
    Batch IN (instrument costs)          :in, 2026-12-20, 2026-12-23
    Gate live + phase 6 minimum          :g, 2026-12-23, 2027-01-05
    section Candidates
    Stable candidates S1′, S3, S2        :s, 2027-01-05, 2027-01-15
    Fast candidates F1, then F2 or F3    :f, 2027-01-12, 2027-01-24
    section Release
    Release check (routes, long play)    :r, 2027-01-24, 2027-01-31
    Alpha v2 (estimate)                  :milestone, 2027-01-31, 0d
```

| Step | When (estimated) | What it takes |
|---|---|---|
| Phase 4 met | about 20 Dec | lane 5's last sittings, the docked split, the refusal fit |
| Batch IN | about 21-23 Dec | the instruments build: what each instrument costs, including the flash counter |
| The gate live, phase 6's minimum | by about 5 Jan | "live" defined, a first change through the gate, a hitch trace and a flash count on the control |
| Stable candidates (S1′, S3, S2) | about 5-15 Jan | per candidate: a build, its own shader store (about 4.5 h), one sitting (about 6 h) |
| Fast candidates (F1's spike, then F2 or F3) | about 12-24 Jan | after IN and F1, as the candidate sheets order them |
| Release check | about 24-31 Jan | every route cold and warm against the floors, and long play sessions |

**What it assumes:**
- the console runs most days through the holidays;
- about half of the candidates pass the gate;
- M1 (keeping pipelines through play) waits for the release after.

**What moves it:**
- a candidate that fails, or that fixes one number by worsening another;
- holidays;
- a second console, which would pull it in by about a week.

Phases 5 and 6 still end on conditions, not dates, so this estimate gets revised as each step is read.

**After alpha v2:** Ocarina of Time on to a steady 30 fps, then round 2 (Pokopia, Orbitals, Donkey Kong Bananza).

## What's here
- `docs/MEASURING.md`, `docs/RUN-CONTRACT.md`: the measuring rules and what a run records.
- `docs/GrowingBlackBeans/package/`: the overview, the technical guide, builds, stops and the route plan.
- `docs/GrowingBlackBeans/`, `docs/Vampinity/`, `docs/waveydude/`: each person's findings and reads.
- `runs/` and `index.csv`: every packed test run, about 3,700 of them.
- `tools/stk/`: the shared scorer and the base check.
- `tools/GrowingBlackBeans/local/`: the log toolkit, the steering tools, the batch kit and the runner tooling.
- [Releases](https://github.com/GrowingBlackBeans/PS5S2/releases): our builds a186-gbb3/4/5 and t134-gbb10, with
  symbols.
- [PS5S2-source](https://github.com/GrowingBlackBeans/PS5S2-source): the T-build source line and our build branches.
- [`PS5S2.md`](PS5S2.md): what this copy holds, and what was taken out and why.

## Credit
**PS5S2 is built on Green Hat Boy**, Vampinity's project, made together with GrowingBlackBeans and waveydude. Its
history, runs, findings and builds are all here with their authors (`CREDITS.md`). The alpha, the T-builds, the runner,
the capture tools and much of the memory work are Vampinity's. The scorer, the two-frame guard, the refusal fit and the
long-play work are waveydude's. It builds on [viejunerd's EglantinePS5 NUP build](https://github.com/viejunerd/Eglantine-PS5-),
[heydemoura's EglantinePS5](https://github.com/heydemoura/EglantinePS5), the
[Eglantine](https://github.com/Djihads80/Eglantine) emulator core, and Eden.

GPL-3.0 (`LICENSE`).
