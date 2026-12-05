# Back trims kit, 20 to 21 Nov 2026: one T201 patch on v4.0b, six docked and two handheld pairs (runs 2235 to 2252)

T201's patch 1335 alone (EDEN_UP_L2215_BACK_TRIMS=1) on play settings v4.0b, in strictly alternating control and arm pairs: 6 docked pairs and 2 handheld pairs, field-to-past-field route, 20 to 21 Nov. 18 run folders (runs 2235 to 2252); 16 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, docked and handheld (each folder's `declared.json` says which).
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
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then 120 s of no input, a short look, a short walk in the area past the field, standing (ends about 300 s after the load).
- **Kit:** 18 starts on T201 with play settings v4.0b: an entry pair (DC0, T0, docked, not counted), part 1 docked (DC1 T1 to DC6 T6) and part 2 handheld (HC1 HT1 HC2 HT2).
- **Arms:** DC and HC are the plain controls. T and HT add EDEN_UP_L2215_BACK_TRIMS=1 (back trims) and nothing else.
- **Fairness:** strictly alternating pairs with the control first; each pair is judged within its own part. The rule set before the kit: both fences lower in 5 of the 6 docked pairs, after fps not lower, and no geometry fault in any clip.
- **Builds in this batch:** T201.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2235 | t201t | DC0 (plain docked control, play settings v4.0b + the two test lines), entry start | T201 | docked | standard | script end (534 s) | clean | no: entry start: one of the first two starts after the install, not counted by the kit's own rule |
| 2236 | t201t | T0 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), entry start | T201 | docked | standard | script end (530 s) | clean | no: entry start: one of the first two starts after the install, not counted by the kit's own rule |
| 2237 | t201t | DC1 (plain docked control, play settings v4.0b + the two test lines), pair 1 | T201 | docked | standard | script end (516 s) | clean, one late white frame | yes |
| 2238 | t201t | T1 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 1 | T201 | docked | standard | script end (529 s) | clean | yes |
| 2239 | t201t | DC2 (plain docked control, play settings v4.0b + the two test lines), pair 2 | T201 | docked | standard | script end (524 s) | clean, whole holds | yes |
| 2240 | t201t | T2 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 2 | T201 | docked | standard | script end (508 s) | clean, whole hold | yes |
| 2241 | t201t | DC3 (plain docked control, play settings v4.0b + the two test lines), pair 3 | T201 | docked | standard | script end (512 s) | clean | yes |
| 2242 | t201t | T3 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 3 | T201 | docked | standard | script end (515 s) | clean | yes |
| 2243 | t201t | DC4 (plain docked control, play settings v4.0b + the two test lines), pair 4 | T201 | docked | standard | script end (509 s) | torn picture, late green frames | yes |
| 2244 | t201t | T4 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 4 | T201 | docked | standard | script end (512 s) | clean | yes |
| 2245 | t201t | DC5 (plain docked control, play settings v4.0b + the two test lines), pair 5 | T201 | docked | standard | script end (533 s) | clean | yes |
| 2246 | t201t | T5 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 5 | T201 | docked | standard | script end (523 s) | clean | yes |
| 2247 | t201t | DC6 (plain docked control, play settings v4.0b + the two test lines), pair 6 | T201 | docked | standard | script end (539 s) | torn picture, late green frame | yes |
| 2248 | t201t | T6 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 6 | T201 | docked | standard | script end (513 s) | torn blocks, late purple frame | yes |
| 2249 | t201t | HC1 (plain handheld control, play settings v4.0b + the two test lines), pair 1 | T201 | handheld | standard | script end (526 s) | clean | yes |
| 2250 | t201t | HT1 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 1 | T201 | handheld | standard | script end (518 s) | clean | yes |
| 2251 | t201t | HC2 (plain handheld control, play settings v4.0b + the two test lines), pair 2 | T201 | handheld | standard | script end (525 s) | clean | yes |
| 2252 | t201t | HT2 (control + EDEN_UP_L2215_BACK_TRIMS=1, back trims), pair 2 | T201 | handheld | standard | script end (515 s) | short torn picture after the load | yes |

## What each kit tested, and what it showed

**Result.** All 18 starts ended at the script end. The kit's own log half of the rule was not met: 3 of 6 docked pairs and 0 of 2 handheld pairs, where the rule wants 5 of 6. The town draws the same with the patch on. No gain is shown, so back trims is dropped as a speed candidate and stays in the build, unset.

**Pictures.** The video shows short broken pictures after the load and late in the town stand in several controls and in the arm starts alike, so they are not from the patch.

## What it does not show

- A speed gain from back trims (3 of 6 docked and 0 of 2 handheld pairs is below the rule).
- A harm from back trims: the town drew the same with it on.
- Anything on play settings other than v4.0b.
- The entry pair, which is not counted.

## Where the verdicts come from

The kit's full read is not kept; the verdicts here are the read's own summary lines (second-checked), and the per-run notes come from the kit plan, the logs' endings and app seconds, and a few video notes. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
