# Park wait kit pw191 and the first two never-run starts, 21 Nov 2026: a memory park switch on T191 + v4.0b (runs 2295 to 2308)

Park wait (`EDEN_UP_L1639_PARK_WAIT=1`) against its control in 6 rounds on the play build T191 with play settings v4.0b, docked: 12 starts, rounds 1, 3, 5 and 6 on the standard route, rounds 2 and 4 on a long stand in the town. The last two runs are the first two starts (K1 control and A1a) of the never-run screening kit nr1, which ran straight after on the same build. 14 run folders (runs 2295 to 2308); 14 counted. Each folder holds the logs as they came off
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
- **Route:** the standard route (works-run1397): the field walk, the big load, the town with the short walk. Rounds 2 and 4 used a long stand route (about 10.5 minutes in the town; it had never run on a console before and worked on the first runs).
- **Kit pw191:** C1 P1 C2 P2 .. C6 P6, strictly alternating, control first. P = control + `EDEN_UP_L1639_PARK_WAIT=1` (the lists have 173 lines for C and 174 for P).
- **Kit nr1:** the first two of 14 starts: K1 (control) and A1a (arm A1: `EDEN_GPU_FENCE=balanced`, `EDEN_NX2_MME_NATIVE=1`, `EDEN_GUEST_SWAP_ALL_POOLS=1`, `EDEN_UP_L1016_TIMING_SLEEP=1`, `EDEN_UP_L1016_STATS=1`). Starts 3 to 14 are in a separate PR.
- **Store:** every start reused the play store (78,737 to 78,740 pipelines).
- **Not counted in the speed comparison:** C6, because its pair P6 crashed.
- **Builds in this batch:** T191.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2295 | pw191 | C1 (round 1 control; standard route) | T191 | docked | standard | script end (513 s) | clean, control | yes |
| 2296 | pw191 | P1 (round 1 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; standard route) | T191 | docked | standard | script end (516 s) | clean, park wait | yes |
| 2297 | pw191 | C2 (round 2 control; long stand in the town) | T191 | docked | long stand | script end (969 s) | clean, control | yes |
| 2298 | pw191 | P2 (round 2 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; long stand in the town) | T191 | docked | long stand | script end (944 s) | clean, park wait | yes |
| 2299 | pw191 | C3 (round 3 control; standard route) | T191 | docked | standard | script end (524 s) | clean, control | yes |
| 2300 | pw191 | P3 (round 3 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; standard route) | T191 | docked | standard | script end (507 s) | clean, but 8.8 s memory wait in the load | yes |
| 2301 | pw191 | C4 (round 4 control; long stand in the town) | T191 | docked | long stand | script end (951 s) | clean, control | yes |
| 2302 | pw191 | P4 (round 4 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; long stand in the town) | T191 | docked | long stand | script end (944 s) | clean, park wait | yes |
| 2303 | pw191 | C5 (round 5 control; standard route) | T191 | docked | standard | script end (522 s) | clean, control | yes |
| 2304 | pw191 | P5 (round 5 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; standard route) | T191 | docked | standard | script end (523 s) | clean, park wait | yes |
| 2305 | pw191 | C6 (round 6 control; standard route) | T191 | docked | standard | script end (513 s) | clean, control | yes |
| 2306 | pw191 | P6 (round 6 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; standard route) | T191 | docked | standard | crash (214 s) | crash in the big load (GPU back thread) | yes |
| 2307 | nr1 | K1 (control: play settings v4.0b + EDEN_TEST_DISCARD_SAVE=1 + EDEN_UP_FAULT_LOG=1) | T191 | docked | standard | script end (509 s) | clean, control | yes |
| 2308 | nr1 | A1a (control + EDEN_GPU_FENCE=balanced, EDEN_NX2_MME_NATIVE=1, EDEN_GUEST_SWAP_ALL_POOLS=1, EDEN_UP_L1016_TIMING_SLEEP=1, EDEN_UP_L1016_STATS=1) | T191 | docked | standard | script end (532 s) | clean; slower | yes |

## What each kit tested, and what it showed

**pw191, 21 Nov: does park wait speed things up, and is it safe in the big load?** HOLD: it does not pass its rule, so v4.0b stays as it is. Speed passed clearly: park wait was faster than its control in all 5 complete rounds, both long stands among them (field 21.4 to 22.3 fps against 18.6 to 18.9, medians 21.7 against 18.7; after the load 15.0 against 13.4). Two harm points failed, and either alone gives HOLD. P6 crashed in the big load about 20 s after the load mark (SIGSEGV on the GPU back thread; the rule counts any arm crash). P3 had a memory wait of 8.8 s and another of 5.0 s, where the controls' longest was 4.1 s. Both events fell in the load, while the screen is black; after load +150 s no start had a frame of 3 s or more. With exactly this kit's env on T191 the like-for-like load crash count is 0 of 24 controls and 1 of 10 park wait starts, which shows events, not a rate and no cause. The same crash address was seen once before without park wait (15 Nov). The second read agreed with the HOLD and fixed nine points (for example that P3's Hang watch event sits inside its long wait, and that this speed lead is the same as an earlier batch's, now in 5 of 5 rounds). The speed lead holds in the long stands: after load +300 s, 13.93 against 16.09.

**nr1 starts 1 and 2, 21 Nov:** K1 is the first control of the never-run screening kit (field 18.88 fps, after the load 13.51) and A1a its first A1 start, which is slower (field 16.01, after the load 12.05, against K1: -2.87 and -1.46). All 3 A1 starts of the kit are below all 5 controls; the member switch is not known and the next step is to split A1. The full kit result is in the separate PR.

## What it does not show

- Whether park wait causes the crash or the long wait: one crash in 10 arm starts against none in the controls cannot separate chance from a real risk.
- Anything after P6's crash: it has no data after about load +20 s.
- A second load, an indoor area, handheld or long play (beyond the two long stands in the town).
- Pictures by eye: the kit's by-eye look was not done when it was read.

## Where the verdicts come from

The kit's read and a second, sceptical read that reran the kit's reader and rechecked every number (where they differ the second read wins); for nr1, the kit's read and its second read. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
