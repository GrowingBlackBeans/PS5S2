# tcwh proving kit, 21 Nov 2026: a walk hitch switch on T191 and the title card causes on T205 (runs 2274 to 2294, without 2275, 2277 and 2279)

A proving kit with two parts on two builds. Part 2 (run first) tested a walk hitch switch on the play build T191 with play settings v4.0b, 4 starts against 4 controls. Part 1 tested two causes of a broken title card on T205 on the small store, in rounds of control, arm B and arm E. All starts are docked on the standard route; the kit was stopped by hand after 14 of the 18 part 1 starts. 18 run folders (runs 2274, 2276, 2278, 2280 to 2294); 18 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, docked (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start.
- **Route:** the standard route (works-run1397): the field walk, the big load, the town with the short walk.
- **Kit:** part 2 on T191, WC controls against WU arms (WC1 WU1 .. WC4 WU4); part 1 on T205, rounds TK TB TE. Part 1 was stopped by hand after 14 of 18 starts (rounds 1 to 4 complete; TK 5, TB 5, TE 4). The four WC controls of part 2 are in another PR.
- **Arms:** WU = WC + `EDEN_UP_WAIT_RECLAIM_URGENT_MS=300`. TK = the control (play settings v4.0 + the two test lines + `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1`). TB = TK + `EDEN_UP_FRITCHII_UNBACKED=1` + `EDEN_UP_RT_OOM_SKIP=1`. TE = TK + `EDEN_NX2_REFUSAL_EVICT=1`.
- **Stores:** part 2 reused the play store (78,737 pipelines). Part 1 used the small boot-list store (3,781 to 3,784 pipelines), shared by all three kinds, so nothing in part 1 carries over to v4.0b or the owner's play.
- **Builds in this batch:** T191, T205.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2274 | tcwh | WU1 (control + EDEN_UP_WAIT_RECLAIM_URGENT_MS=300, the urgent reclaim line) | T191 | docked | standard | script end (530 s) | clean, urgent wait arm | yes |
| 2276 | tcwh | WU2 (WU arm, as WU1) | T191 | docked | standard | script end (513 s) | clean, urgent wait arm | yes |
| 2278 | tcwh | WU3 (WU arm, as WU1) | T191 | docked | standard | script end (518 s) | clean, urgent wait arm | yes |
| 2280 | tcwh | WU4 (WU arm, as WU1) | T191 | docked | standard | script end (525 s) | clean, urgent wait arm | yes |
| 2281 | tcwh | TK1 (title card control: T205, play settings v4.0 + the two test lines, small store) | T205 | docked | standard | script end (537 s) | clean, control | yes |
| 2282 | tcwh | TB1 (arm B: control + EDEN_UP_FRITCHII_UNBACKED=1, EDEN_UP_RT_OOM_SKIP=1) | T205 | docked | standard | script end (512 s) | clean, arm B | yes |
| 2283 | tcwh | TE1 (arm E: control + EDEN_NX2_REFUSAL_EVICT=1) | T205 | docked | standard | script end (510 s) | clean, arm E | yes |
| 2284 | tcwh | TK2 (title card control: T205, play settings v4.0 + the two test lines, small store) | T205 | docked | standard | script end (535 s) | clean, control | yes |
| 2285 | tcwh | TB2 (arm B: control + EDEN_UP_FRITCHII_UNBACKED=1, EDEN_UP_RT_OOM_SKIP=1) | T205 | docked | standard | crash (302 s) | crash | yes |
| 2286 | tcwh | TE2 (arm E: control + EDEN_NX2_REFUSAL_EVICT=1) | T205 | docked | standard | script end (528 s) | clean, arm E | yes |
| 2287 | tcwh | TK3 (title card control: T205, play settings v4.0 + the two test lines, small store) | T205 | docked | standard | script end (519 s) | clean, control | yes |
| 2288 | tcwh | TB3 (arm B: control + EDEN_UP_FRITCHII_UNBACKED=1, EDEN_UP_RT_OOM_SKIP=1) | T205 | docked | standard | crash (297 s) | crash | yes |
| 2289 | tcwh | TE3 (arm E: control + EDEN_NX2_REFUSAL_EVICT=1) | T205 | docked | standard | crash (241 s) | crash | yes |
| 2290 | tcwh | TK4 (title card control: T205, play settings v4.0 + the two test lines, small store) | T205 | docked | standard | script end (524 s) | clean, control | yes |
| 2291 | tcwh | TB4 (arm B: control + EDEN_UP_FRITCHII_UNBACKED=1, EDEN_UP_RT_OOM_SKIP=1) | T205 | docked | standard | script end (515 s) | clean, arm B | yes |
| 2292 | tcwh | TE4 (arm E: control + EDEN_NX2_REFUSAL_EVICT=1) | T205 | docked | standard | crash (245 s) | crash | yes |
| 2293 | tcwh | TK5 (title card control: T205, play settings v4.0 + the two test lines, small store) | T205 | docked | standard | script end (511 s) | clean, control | yes |
| 2294 | tcwh | TB5 (arm B: control + EDEN_UP_FRITCHII_UNBACKED=1, EDEN_UP_RT_OOM_SKIP=1) | T205 | docked | standard | script end (509 s) | clean, arm B | yes |

## What each kit tested, and what it showed

**Part 2, 21 Nov: does the urgent reclaim line cut the walk hitch?** On T191 with v4.0b, 4 against 4. The line failed the kit's rule: memory waits of 1 s or more 23 for the arm against 42 for the controls (the rule wanted 10.5 or fewer), walk hits 2 of 4 against 1 of 4. The line did act (waits ending at 300 to 449 ms: 24 against 2), but every long wait fell at the load and none in the walk window, so the kit never saw the switch at the walk. It is dropped. The second read removed the claim that this proves the other code path; the code step for the hitch rests on the earlier dive's own lead only.

**Part 1, 21 Nov: what causes the broken title card?** On T205 with the small store, 14 of 18 starts. Every control showed a broken arrival picture (5 of 5 by the wide count, 3 of 5 by the kit's own words). Arm B showed a clean title card in every start that reached it (3 full, 1 half, 1 none), so the cause is shown by a test at lead strength. Cost: crashes in B 2 of 5, in E 2 of 4, in the controls 0 of 5 (a hint only). Nothing is ready for a build yet; the next step is a harm test of arm B.

## What it does not show

- Whether arm B is safe: 2 of 5 crashed, and 5 starts cannot give a rate.
- Anything on the play build: part 1's small store does not carry to v4.0b.
- That the walk hitch switch works: the waits it changed were all at the load, not in the walk.
- Part 1's rounds 5 and 6, which were not run.

## Where the verdicts come from

The kit's read and a second, sceptical check of it, kept as a short hand-off summary. The full read is not kept, so the per-run notes are mechanical (the plan's arm and the runner's ending and seconds) plus the kit-level lines. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
