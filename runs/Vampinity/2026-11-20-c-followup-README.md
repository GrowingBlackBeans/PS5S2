# C follow-up kit, 20 Nov 2026: three harm leads (WA, GW, SC) one at a time, handheld on T197M (runs 2201 to 2214)

A follow-up to batch C's three harm leads, WA, GW and SC, each run alone against its own controls: 14 starts in 5 chunks on the T197M test build, handheld, play settings v4.0, the short stand route, 20 Nov. 14 run folders (runs 2201 to 2214); 14 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, handheld (each folder's `declared.json` says which).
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
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then a short look and standing (the short stand route, ends about 200 s after the load).
- **Kit:** 14 starts in 5 chunks (cf1 to cf5) on T197M, handheld, play settings v4.0 (not v4.0b). The control is batch C's own control, byte for byte; each arm is that control plus its one line.
- **Arms:** K control (5 starts). WA adds EDEN_NX2_PAGE_RANGE_WALK_AHEAD=1. GW adds EDEN_UP_GC_WRITEBACK_SKIP=1. SC adds EDEN_UP_STAGING_CAP_MIB=64. 3 starts each.
- **Fairness:** the first start is a control, every chunk has a control, no switch runs twice in a row, and WA and GW each run once at places 1, 2 and 3 of a chunk (SC at 1, 2 and 1), so an effect of the place in the chunk does not pass as an effect of a switch.
- **Builds in this batch:** T197M.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2201 | cf | K (batch C control, plain: v4.0 + the two test lines) (chunk cf1, start K1) | T197M | handheld | short stand | script end (418 s) | short broken picture after the load | yes |
| 2202 | cf | WA (control + EDEN_NX2_PAGE_RANGE_WALK_AHEAD=1) (chunk cf1, start WA1) | T197M | handheld | short stand | script end (433 s) | clean | yes |
| 2203 | cf | GW (control + EDEN_UP_GC_WRITEBACK_SKIP=1) (chunk cf1, start GW1) | T197M | handheld | short stand | script end (406 s) | clean | yes |
| 2204 | cf | WA (control + EDEN_NX2_PAGE_RANGE_WALK_AHEAD=1) (chunk cf2, start WA2) | T197M | handheld | short stand | script end (423 s) | clean | yes |
| 2205 | cf | SC (control + EDEN_UP_STAGING_CAP_MIB=64) (chunk cf2, start SC1) | T197M | handheld | short stand | script end (408 s) | clean | yes |
| 2206 | cf | K (batch C control, plain: v4.0 + the two test lines) (chunk cf2, start K2) | T197M | handheld | short stand | script end (428 s) | frozen black blocks after the load | yes |
| 2207 | cf | GW (control + EDEN_UP_GC_WRITEBACK_SKIP=1) (chunk cf3, start GW2) | T197M | handheld | short stand | script end (416 s) | clean | yes |
| 2208 | cf | K (batch C control, plain: v4.0 + the two test lines) (chunk cf3, start K3) | T197M | handheld | short stand | script end (408 s) | brief near-black after the load | yes |
| 2209 | cf | WA (control + EDEN_NX2_PAGE_RANGE_WALK_AHEAD=1) (chunk cf3, start WA3) | T197M | handheld | short stand | script end (405 s) | clean | yes |
| 2210 | cf | SC (control + EDEN_UP_STAGING_CAP_MIB=64) (chunk cf4, start SC2) | T197M | handheld | short stand | script end (406 s) | frozen dim picture after the load | yes |
| 2211 | cf | GW (control + EDEN_UP_GC_WRITEBACK_SKIP=1) (chunk cf4, start GW3) | T197M | handheld | short stand | script end (411 s) | white smear after the load | yes |
| 2212 | cf | K (batch C control, plain: v4.0 + the two test lines) (chunk cf4, start K4) | T197M | handheld | short stand | script end (411 s) | clean | yes |
| 2213 | cf | SC (control + EDEN_UP_STAGING_CAP_MIB=64) (chunk cf5, start SC3) | T197M | handheld | short stand | script end (414 s) | clean | yes |
| 2214 | cf | K (batch C control, plain: v4.0 + the two test lines) (chunk cf5, start K5) | T197M | handheld | short stand | script end (430 s) | short broken picture, one walk freeze | yes |

## What each kit tested, and what it showed

**What it tested.** Batch C had flagged three leads as possible harm (WA, GW, SC). This kit ran each one alone, 3 starts each, against 5 controls of its own. All 14 starts ended at the script end.

**Result.** None of batch C's three harm leads came back against the kit's own 5 controls. WA, GW and SC give no speed. The GW and SC harm leads are dropped. WA gets no more console time until it has a count line of its own.

**Pictures.** Short broken pictures right after the load into the town showed in 4 of the 5 controls and in 2 of the 9 arm starts. That is a base problem of the build, not of a switch.

## What it does not show

- A speed gain from WA, GW or SC (none shown).
- Anything on v4.0b or on a docked start: all 14 starts are handheld on v4.0.
- A harm verdict in the other direction: 3 starts per arm only show that batch C's lead did not repeat.
- The play build: T197M is a test build.

## Where the verdicts come from

The kit's full read is not kept; the verdicts here are the read's own summary lines (second-checked), and the per-run notes come from the kit plan, the logs' endings and app seconds, and a few video notes. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
