# Indoor talk-route starts of 23 to 25 Nov 2026: park wait (N3), the look guard (N2R), padded square (NP), T217's skip count, shadow registers (SR)

The indoor talk route: field, the big load into the town, a door, inside a building, the walk up to a person and the talk. Five kits on T191, T209 and T217. 26 run folders (runs 2343 to 2348, 2395 to 2407, 2464 to 2467, 2480 to 2482); 23 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x; docked unless the table's route is GBB's field script
  (batch D's handheld runs). Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md. Starts that the reads used with a caveat (for example a
  false inside mark) stay "yes", with the caveat in the result.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment: several kits
  ran with the picture covered or did not judge it.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start; where a start later threw
  the store away, the result line says so.
- **Routes:** N2R's entry start P0 and T217's plain start use the standard route (works-run1397). Every other start
  uses the same family of 186-line scripts: the field walk, the big load into the town, the
  town walk to a door (an "(A) Open" look, then a re-look), inside, the walk up to a person, the talk presses and a
  300 s stand. N2R's E variant makes no talk press. SR's script carries the door fix (a short straight push before the
  re-look gives up). The door look is marginal on this route: a sighting while Link runs sideways across the step
  often leaves him outside (the 25 Nov door read).
- **Crash classes used by these kits:** class **B** = the test script's own picture read (a 7.9 MiB screenshot buffer)
  found no memory and the app stopped (a test-tool end, not something a player meets); **B-dropped** = the look guard
  dropped that read and the start went on; class **G** = a game-side SIGSEGV in generated code. A heap `bad_alloc`
  on a CPU core is named as such (NP's rule files it as "other crash").
- **Stores:** T191 starts reused prep_5093ab9e; T209 and T217 starts reused prep_c7869791, except SR's S1 (below).
- **Builds in this batch:** T191, T209, T217.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2343 | n3 | C1 (control) | T191 | indoor talk (N3) | script end (917 s) | clean; indoors, crawled | yes |
| 2344 | n3 | P1 (EDEN_UP_L1639_PARK_WAIT=1) | T191 | indoor talk (N3) | crash (452 s) | crash, class B (likely) | yes |
| 2345 | n3 | C2 (control) | T191 | indoor talk (N3) | crash (475 s) | crash, class B (stack) | yes |
| 2346 | n3 | P2 (EDEN_UP_L1639_PARK_WAIT=1) | T191 | indoor talk (N3) | crash (462 s) | crash, class B (likely) | yes |
| 2347 | n3 | C3 (control) | T191 | indoor talk (N3) | script end (893 s) | clean; stood outside the door | yes |
| 2348 | n3 | P3 (EDEN_UP_L1639_PARK_WAIT=1) | T191 | indoor talk (N3) | script stopped (474 s) | town stall, then door miss | yes |
| 2395 | n2r | P0 (entry, plain, standard route) | T209 | standard | crash (237 s) | crash in the load (class G) | yes |
| 2396 | n2r | E1 (no talk press) | T209 | indoor talk, E | script stopped (485 s) | door miss | no: door miss: never got indoors, so the kit's read set it aside as not readable |
| 2397 | n2r | T1 (talk presses) | T209 | indoor talk, T | crash (486 s) | crash indoors (heap) | yes |
| 2398 | n2r | T2 (talk presses) | T209 | indoor talk, T | script end (857 s) | crawl indoors, then recovered | yes |
| 2399 | n2r | E2 (no talk press) | T209 | indoor talk, E | script end (887 s) | crawl indoors | yes |
| 2400 | n2r | E3 (no talk press) | T209 | indoor talk, E | script end (872 s) | crawl indoors | yes |
| 2401 | n2r | T3 (talk presses) | T209 | indoor talk, T | script end (898 s) | crawl indoors, then recovered | yes |
| 2402 | np | C1 (control) | T209 | indoor talk, re-look | crash (535 s) | slow inside, then crash | yes |
| 2403 | np | P1 (EDEN_UP_L1868_PADDED_SQUARE=1) | T209 | indoor talk, re-look | script stopped (486 s) | door miss | no: door miss: never went through the door, so the kit's rule could not count it |
| 2404 | np | P2 (EDEN_UP_L1868_PADDED_SQUARE=1) | T209 | indoor talk, re-look | script stopped (494 s) | door miss | no: door miss: never went through the door, so the kit's rule could not count it |
| 2405 | np | C2 (control) | T209 | indoor talk, re-look | script end (863 s) | slow inside; ran to the end | yes |
| 2406 | np | C3 (control) | T209 | indoor talk, re-look | crash (516 s) | slow inside, then crash (class G) | yes |
| 2407 | np | P3 (EDEN_UP_L1868_PADDED_SQUARE=1) | T209 | indoor talk, re-look | script end (872 s) | clean; fluent inside | yes |
| 2464 | t217 | plain start | T217 | standard | script end (522 s) | clean; store kept | yes |
| 2465 | t217 | crawl-1 (+ EDEN_UP_SKIPDRAW_COUNT=1, EDEN_UP_EMPTY_DRAW_STATS=1, EDEN_UP_ENCORE_STALL_SNAPSHOT=1) | T217 | crawl | crash (236 s) | crash in the big load | yes |
| 2466 | t217 | crawl-2 (+ the skip count) | T217 | crawl | script stopped (499 s) | stall in the load, then door miss | yes |
| 2467 | t217 | crawl-3 (+ the skip count) | T217 | crawl | script stopped (491 s) | stall in the load, then door miss | yes |
| 2480 | sr | K1 (control) | T217 | crawl + door fix | crash (491 s) | crash inside (SIGSEGV) | yes |
| 2481 | sr | S1 (EDEN_UP_SHADOW_REGISTERS=1), cold store | T217 | crawl + door fix | crash (483 s) | crash inside; 0 rejected draws | yes |
| 2482 | sr | K2 (control) | T217 | crawl + door fix | script end (859 s) | ran to the end | yes |

## What each kit tested, and what it showed

**N3, 23 Nov, T191, 3 v 3 (C1 P1 C2 P2 C3 P3): does park wait (`EDEN_UP_L1639_PARK_WAIT=1`) make the indoor slowdown
worse?** The rule written before the run says **HOLD**; in substance the kit could not answer. No park-wait start
stood indoors long enough to compare: P1 and P2 crashed 38 and 50 s after the door (class B), P3 missed the door. C3's
inside mark was false (the video shows it outside the closed door). Three crashes in six, all class B (C2 proven by its
stack, P1 and P2 very likely), 0 class G. Beside the rule: park wait was faster in the field in all three rounds
(21.95 to 22.15 against 18.40 to 19.11 fps), and P3 had a 9.6 s frame in the town at load +180 s with no script look
open (a game-side stall in one start).

**N2R, 24 Nov, T209 with the look guard: does the guard stop the class B ends, and does "only the talk crawls" come
back?** 0 GPUBack out-of-memory ends in six (N2 on T191: 4 in 6); four starts lived through a guard drop to their
script end. The rule's word is **GUARD LOSS SIGN** (a lead, so HOLD): E2 had a Hang watch event 6.8 to 9.1 s after a
guard drop. Question 2: **E CRAWLS TOO, EARLY**: both readable E starts and both readable T starts crawled, the first
low window at door +40 s in all four, before any press. So the talk press is not what starts the crawl on this route.
P0 (the entry start) crashed in the big load (class G); T1 crashed indoors on a heap `bad_alloc`; E1 missed the door.

**NP, 24 Nov, T209, 3 v 3: does the padded square (`EDEN_UP_L1868_PADDED_SQUARE=1`) keep the inside fluent?** The rule
says **NOT ENOUGH** (a hold): it needed 2 P starts inside and only P3 got in; P1 and P2 lost the door on the re-look.
All 3 controls were inside and all 3 crawled (first window under 5 fps at door +33 to +35). P3 never slowed (21.65 fps
or more in every 10 s window to door +120, 0 stalls), but it did not get the talk: it stood at the weapon rack, so
after about door +35 its scene differs from the controls'. Both door misses fell on P (3 of 3 P saw the Open label
late, 0 of 3 C): a lead, not a padded-square effect shown.

**T217 kit, 25 Nov: T217's skip counter (`EDEN_UP_SKIPDRAW_COUNT=1` with `EDEN_UP_EMPTY_DRAW_STATS=1`).** The plain
start matched T216's (store kept, field 18.8 fps). The count worked in all 3 crawl starts (one on line, its total equal
to the empty-draw stats). It shows the rejected 0x26b0 program skipped about once a frame on the field walk, never after
the load, and the shadow pair once a frame throughout. The question about our dark spells got **NO VERDICT**: no start
reached the inside (crawl-1 crashed in the load, crawl-2 and crawl-3 stopped at the door) and the recordings were
covered by an on-screen panel. All 3 stalled in the big load.

**SR, 25 Nov, T217 with the door fix: does `EDEN_UP_SHADOW_REGISTERS=1` take the rejected draws to 0?** Only pair 1
(K1 S1) and one more K ran before the console dropped off Wi-Fi; the rule needs 2 of 3 pairs: **NO VERDICT**. S1 had 0
rejected draws (K1 776, K2 998), but S moves the store to its own folder, so S1 also booted with an empty store: cold
and S cannot be split from one start. K1 and S1 crashed inside the same way (SIGSEGV in generated code on a guest CPU
thread), so the crash is not S as far as this shows. The door fix got all three starts indoors by the route's rule.

## What it does not show

- Whether park wait, the padded square or the shadow registers help or harm indoors: each kit ended HOLD, NOT ENOUGH
  or NO VERDICT.
- The picture: N3 and NP were judged on single frames; T217 and SR recordings were covered by a panel.
- Any rate: 3 v 3 kits on one route, docked, at most two builds per kit.

## Where the verdicts come from

N3: the kit's read and its second, sceptical read (HOLDS WITH FIXES). N2R and NP: each kit's read written against the
rule fixed before the starts, with a second check (AGREE-WITH-FIXES). T217 and SR: each kit's read plus a second
reader's check, as summarised in our 25 Nov report-backs. One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
