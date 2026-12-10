# How we measure (the shared regime)

**Agreed 15 Nov 2026 between the three of us, after the first alpha.** This is the shared part of the
work.

> **The agreement was made in chat, not in the repo.** Nothing in the GHB discussions records it: D9
> has Vampinity agreeing to the workflow doc and to "the measuring and privacy parts", and nothing
> about a control, a route, a scorer or a gate. So anyone reading the repo — including a future
> session of ours, or anyone's assistant — would conclude it was never agreed. **Writing it down is
> the first task, not an afterthought.** This file is that record until it is posted.
>
> **16 Nov: the public version is written and held.** `sessions/2026-11-16/posts/ghb-docs-MEASURING.md` is the shared
> copy for GHB `docs/MEASURING.md`, and `sessions/2026-11-16/posts/ghb-phase4-change-plan.md` has the other three
> changes (the approved move of the workflow proposal, the `AGENTS.md` line, the section-5 pointer).
> Nothing is pushed: it goes out with the one consolidated message to the team.
>
> **Also 16 Nov: the freeze narrowed.** Vampinity is keeping his own builds and tests going with
> everything new off by default. What is frozen is the base, not everyone's work. `OVERVIEW.md` is what and why, `TECHNICAL.md` is how our own machinery works, and this
file is the one thing everyone follows so that any two runs can be compared.

> **Status: proposed. Parts already exist, split between people.** `index.csv` is most of the results
> table, Vampinity's `field-to-past-field.txt` is most of the route, his `memmap.py` and
> `crash_census.py` are three of the scorer's columns, and he already gates every T-build. What does
> not exist is one control all three of us run, four more columns, and one scorer over both toolkits.
> Until that exists, treat every cross-person comparison as unreliable. See `drafts/draft-d9-direction-after-the-alpha.md` for the case.

## Why

Three facts forced this:

- **Different controls.** Vampinity runs T186 + play settings v4.0 on firmware 12.40. We run
  t134-gbb9 with our everyday env on 13.60. waveydude runs his own W-builds. When two of us disagree
  about a number, nothing tells us whether the fix moved it or the baseline did.
- **No regression signal.** 1,321 runs in GHB and no way to ask whether last week's change cost
  anything. Improvements may have broken things nobody has looked at since.
- **Nobody can check anyone.** Most boxes on the coverage maps (#5, #6, #7, #8 and `drafts/img/topsight.svg`)
  are still dashed. Chasing one more bug does not change that; measuring does.

## The four rules

### 1. One control

One base build and one `env.txt`, frozen, which nobody edits in place: **T186 + play settings v4.0**
(`envs/Vampinity/play-v40.env.txt` in GHB).

A test changes **exactly one line** from the control. Two lines is two tests. If a switch needs
another switch to act, say so in the run notes and treat the pair as the unit.

**Known wrinkle:** v4.0 is frame-ahead-off (it drops `EDEN_NX2_FRAMES_AHEAD`, `EDEN_UP_AHEAD_GUARD`
and `EDEN_GBB_GUARD_EARLY`). Our T134 builds have no `EDEN_GBB_GUARD_EARLY` at all, so our envs and
his are not the same even when they look the same. This is exactly the kind of thing the control is
meant to end.

### 1a. The base check (10 Dec 2026): a result counts only on the control's base

**Every post-alpha roadmap result (phase 4 onwards), ours or anyone's, counts only if each of its starts ran on
the control's base:** the alpha T186 eboot, and the control env changed by that test's own lines and nothing else.
Firmware and console mode may differ (12.40 and docked are agreed); the build and the env may not.

- **The build is told by its compile time, never by its version number.** Every T-build since the alpha prints
  `01.219.028`; only the boot trace's time tells them apart. The alpha is `01.219.028 (Nov 14 2026 23:24:15)`.
- **The env:** the alpha's `env.txt` plus the test's own lines. The one firmware exception is swap-ahead: 2048 on
  13.x, 12288 (the alpha's own value) elsewhere. A play env (v4.0b, v4.0c, v4.0d…) is not the control.
- **Checked by a tool, not by eye:** `gbb-tools/stk/base_check.py RUN… --alpha-env alpha-T186/PPSA98515/env.txt`.
  It reads the build from the boot trace and the env from each run, takes the test's lines from `declared.json`
  (or `--arm`), and says "control base", "control base + arm" or "OFF BASE" with the reasons. Exit 1 if any start
  is off base.
- **A run off base isn't thrown away.** It is labelled "on <build + env>". It can inform, but it can't close a
  roadmap item, settle a switch's verdict, or count toward a phase.
- **Reviews check it first.** Before approving any PR whose result is meant for the roadmap, run the base check on
  its runs and quote its last line in the review. No base check, no approval.

Why (10 Dec): phase 4 kits run on a play build and play env (T191bsqW + v4.0d, seven lines from the control) were
put on the phase 4 board, approved in review and counted on the roadmap, and nobody checked the base. The version
number was the same as the alpha's, which is why it read as the control.

### 2. Controlled routes (not one route)

**Five scopes, each controlled** — the **baseline** (a brand-new start through the title, the opening and
into the village), Kokiri's four stops, the field, the area after the field, and a later area. They are
not interchangeable: each answers a different question, has its own script and its own metric, and is in
a different state. The breadth band of the dossier is the source for this, and "breadth is itself a
measurement": five areas run on five different builds tells us nothing we can compare.

**Corrected 17 Nov (the user's):** this said four scopes and left the baseline out, although the baseline
route is the one every control start so far has run (runAC1, AC3, CC1–CC3) and the one the cold floors
come from. It is a scope like the others. The later area is waveydude's to script; he took it on 17 Nov.
The public write-up still has the old four-row table
(`sessions/2026-11-16/posts/ghb-docs-MEASURING.md` §2) and needs a line when the next version goes out.

What is shared is the control on them: a route is scripted, runs on the control build and env, and
repeats. One **start point** per scope (not a shared save file — saves stay each person's own, and his
routes README says so). The field scope's steps: **the field → the load → the area after it**, with
timestamps at the points we care about so flashes, hitches and crashes can be placed rather than just
counted.

It must be scripted, or it does not repeat: hand-played stops drift up to 9.9% (KW2 against GS1), and up to 12% at stop D
across three hand runs, against 0.7-2.3% scripted. **Vampinity's
`tools/Vampinity/routes/field-to-past-field.txt` already scripts this route** — adopt it rather than
write a third one.

**Settled 16 Nov, our route set:** the baseline is Vampinity's new-game route
(`zelda-first-start-watch-wait-30s.v6.txt`, a brand-new start through the opening into the village) — on the control
it missed the house door on 1 start in 10 here (3 of 3 with swap-ahead at 12288); a retried v7 was tried and closed on 17 Nov, and the door
approach is to be steered from a capture instead;
Kokiri is `kokiri-four-stops.txt`; the field and the area after it are `field-to-past-field.txt`, with
`field-to-past-field-stand.txt` for work inside the field. The table, start points and scoring windows
are in `TECHNICAL.md` §6. The field route needs a field save of our own, which we have not made yet.

**Four starts a side for a verdict**, three for a screen. Agreed on D5; Vampinity's wording in D9 is
"4 runs a side where there's room", which is the honest version — console time is real.

### 3. One scorer

One command that reads a whole **run folder** — not just `eden_log`, because the memory lines are in
`stderr.log` and the crash class is in the crash file — and prints the same row every time:

| column | from |
|---|---|
| median fps | `nx2:vi2 5 s` windows, play windows only |
| p10 fps | same |
| worst frame ms | same |
| shader builds in play | `pipeline built on the GPU thread` |
| largest free block **at the peak** | `RADV_PS5_MEMORY available_mib` (**largest block, not total** — see the gotcha below) |
| hitch ms a minute | the flight recorder, plus `frame_max` |
| flashes a minute | his `count_flashes.py`, from capture video |
| game speed | his 0950/0951 |
| survival, n of N | did the start get through the load |
| crash class | the crash report, plus `EDEN_HEAP_FAILURE` counts |

Plus the conditions, so two rows can be told apart: **build hash, firmware, env hash, cache state,
session age, handheld or docked, in-game time.**

Most of the pieces exist already in `gbb-tools/eglog/`: `runreport.py` does fps per regime,
`anatomy.py` does the per-stop work, `checkrun.py` validates the log against the env, `count_flashes.py` (his, needs a 60 fps capture video, not a log) counts flashes.
**Not `flashdet.py`** — its own docstring marks it superseded by his. The job is one front door over them, not new science.

> **16 Nov: waveydude has built it.** `stk_score.py` and `stk_index.py`, 129 runs in `scores.csv`,
> `NULL` for a missing number and never 0, and a `*_source` column per metric. **Do not build a second
> one.** We have asked him for it; until it arrives we have not read the code, so the row above is
> still the contract and his implementation is not yet checked against it.
>
> **The memory column has a trap, and we measured it.** `EDEN_MEM_CENSUS ... largest=` (what
> `memmap.py` and his scorer read) is in 91 of 1,324 packed runs; `RADV_PS5_MEMORY ... available_mib=`
> (what our new `memfree.py` reads) is in 1,160. On the 90 runs carrying both they agree at the same
> moment — median difference 0 MiB over 2,888 paired readings — but a run's **minimum** differs by up
> to 300 MiB, because the census samples ~5× more often. The driver line's minimum is biased high, the
> two must never share a column, and every row must say which line it used. They are also on different
> clocks: the census on the script clock, the driver line on the app clock, offset by
> `EDEN_GUEST_START`. Full numbers:
> `sessions/2026-11-16/findings/findings-2026-11-16-second-memory-reader.md`.

### 4. The regression gate

A change goes into the base if the row can be explained. **Not "nothing may get worse":** frame ahead
off costs 1.5-3 fps and removes the flashes, and under an absolute rule the alpha itself would not
have shipped. A trade across columns is fine. An unexplained loss is not.

Vampinity already runs a gate of this kind on every T-build (new switches unset, against the build
before). The missing part is that it is his, not shared, and not automatic.

"Worse" needs a noise floor per number, measured from the control arm, not guessed. We learned this
the hard way: a 3% threshold at stop D would have manufactured results, because D's own control
spread is 5.6%.


**16 Nov, answers so far.** **waveydude: yes**, adding that a row counts against the control only if it
booted on the same shader store — store name and pipeline count in the row — because a stamp switch
swaps the store silently and moves fps (it is what invalidated his evict10 numbers). Our `runAC2` shows
the stamp line is not enough on its own: it said `new (0 pipelines)` yet loaded a driver cache and 921
pipeline records, so the row also needs `Total Pipeline Count` and whether the driver cache was loaded.
**Vampinity: not yet answered.** Details: `sessions/2026-11-16/findings/review-2026-11-16-waveydude-scorer.md`.

## Gotchas this regime exists to prevent

- **A build with the alpha's version number isn't the alpha.** See 1a: check the compile time, with the tool.
- **`available_mib` is the largest free block, not the total.** The emulator's own source says so
  (`headless/performance.cpp`). We read it as the total and published a wrong conclusion twice in one
  day. The ledger line says "out of the pool", so free = pool − ledger.
- **Three runs a side is a screen, not a verdict.** We gave Vampinity guard numbers on three.
- **Instruments distort what they measure.** `EDEN_GBB_BACK_CALLS` +25% on the back, the thread
  profiler +12%. A probe left on in a control arm is a silent bias — this is why patch 1039 matters
  and 1038 alone does not.
- **The console's `logs/` keeps every past session.** Match by pid, or use `EDEN_GBB_LOG_SESSION=1`.

## How a change gets in

See `drafts/img/howchangeslandin.svg`. In words: start from the control → change one line → run the
route → score it → check the gate → open a pull request into `develop` → one other person reads it →
it goes in.

`develop` is for build changes. Notes, runs and docs still go straight to `main`.

## What is each person's, and what is shared

Agreed between the three of us. The right-hand column marks where the evidence lives, because only
some of it is written down:

| | shared | each person's own | where it is recorded |
|---|---|---|---|
| privacy rules (no names, paths, console user numbers) | **yes** | — | D9, in writing |
| decision rules written before the run | **yes** | — | D9, in writing |
| scripted places, the four numbers, 4 a side where there's room | **yes** | — | D9, in writing |
| control, route, scorer | **yes** | — | GHB `docs/MEASURING.md` |
| the gate | **yes, closed**, for changes to the shared base (`main`: the base, the alpha, the control) — Vampinity, PR #11 review and Discord, 17 Nov | rules for your own test builds | GHB `docs/MEASURING.md` §4 (PR #11, merged as `06fc4b1` after the 17 Nov history rewrite) |
| `develop` and pull requests | **yes** | — | **chat only, not yet in the repo** |
| working folder layout | — | yours | D9 |
| build names | — | his stay `T<n>`, ours `t<base>-gbb<n>`, waveydude's `W-<n>` | D9 |
| session routine, filing, transcripts | — | yours | D9 |

He is adopting, on his side: the "what's retracted" and "in flight, with whom" headings, the
controller and copy-back header in run envs, largest free block at the peak as a fourth number, and
four runs a side where there is room.
