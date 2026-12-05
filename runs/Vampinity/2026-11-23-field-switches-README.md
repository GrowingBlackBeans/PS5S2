# Single-switch A/B starts on T191 + v4.0b, 23 to 25 Nov 2026: descriptor start size (MEMT), the A1 split (A1S), heap arenas (ARN) (runs 2368 to 2375, 2433 to 2447, 2452 to 2463)

Single-switch A/B starts on the play build T191 with play settings v4.0b, on the standard route. 35 run folders (runs 2368 to 2375, 2433 to 2447, 2452 to 2463); 35 counted. Each folder holds the logs as they came off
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
- **Route:** the standard route (works-run1397), docked. Every start reused the owner's store prep_5093ab9e
  (78,757 to 78,758 pipelines) on T191 (eboot 84,805,134 bytes, Nov 15 2026 20:47:19).
- **Control:** play settings v4.0b plus the standing test lines (`EDEN_TEST_DISCARD_SAVE=1`, `EDEN_UP_FAULT_LOG=1`).
  Each arm changes one thing (`arm_lines` in each `declared.json`; ARN's A arm leaves `EDEN_HEAP_KEEP_ARENAS=1` out).
- A1S's starts 11 to 15 ran on 25 Nov, the day after starts 1 to 10; the kit's chunks and controls stayed the same.
- **Builds in this batch:** T191.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2368 | memt | K1 (control) | T191 | standard | script end (537 s) | clean | yes |
| 2369 | memt | M1 (EDEN_DESCRIPTOR_START_DIV=8) | T191 | standard | script end (523 s) | clean | yes |
| 2370 | memt | M2 (EDEN_DESCRIPTOR_START_DIV=8) | T191 | standard | script end (514 s) | clean | yes |
| 2371 | memt | K2 (control) | T191 | standard | script end (518 s) | clean | yes |
| 2372 | memt | K3 (control) | T191 | standard | script end (515 s) | clean | yes |
| 2373 | memt | M3 (EDEN_DESCRIPTOR_START_DIV=8) | T191 | standard | script end (514 s) | clean; one Hang watch event | yes |
| 2374 | memt | M4 (EDEN_DESCRIPTOR_START_DIV=8) | T191 | standard | script end (515 s) | clean | yes |
| 2375 | memt | K4 (control) | T191 | standard | script end (518 s) | clean | yes |
| 2433 | a1s | K1 (control) | T191 | standard | script end (516 s) | clean | yes |
| 2434 | a1s | F1 (EDEN_GPU_FENCE=balanced) | T191 | standard | script end (519 s) | clean; slower field | yes |
| 2435 | a1s | N1 (EDEN_NX2_MME_NATIVE=1) | T191 | standard | script end (514 s) | clean | yes |
| 2436 | a1s | P1 (EDEN_GUEST_SWAP_ALL_POOLS=1) | T191 | standard | script end (516 s) | clean | yes |
| 2437 | a1s | K2 (control) | T191 | standard | script end (518 s) | clean | yes |
| 2438 | a1s | T1 (EDEN_UP_L1016_TIMING_SLEEP=1 + EDEN_UP_L1016_STATS=1) | T191 | standard | script end (512 s) | clean | yes |
| 2439 | a1s | S1 (EDEN_UP_L1016_STATS=1) | T191 | standard | script end (518 s) | clean | yes |
| 2440 | a1s | T2 (EDEN_UP_L1016_TIMING_SLEEP=1 + EDEN_UP_L1016_STATS=1) | T191 | standard | script end (528 s) | clean | yes |
| 2441 | a1s | K3 (control) | T191 | standard | script end (526 s) | clean | yes |
| 2442 | a1s | K4 (control) | T191 | standard | script end (529 s) | clean | yes |
| 2443 | a1s | S2 (EDEN_UP_L1016_STATS=1) | T191 | standard | script end (538 s) | clean | yes |
| 2444 | a1s | P2 (EDEN_GUEST_SWAP_ALL_POOLS=1) | T191 | standard | script end (532 s) | clean | yes |
| 2445 | a1s | F2 (EDEN_GPU_FENCE=balanced) | T191 | standard | script end (526 s) | clean; slower field | yes |
| 2446 | a1s | N2 (EDEN_NX2_MME_NATIVE=1) | T191 | standard | script end (524 s) | clean | yes |
| 2447 | a1s | K5 (control) | T191 | standard | script end (522 s) | clean | yes |
| 2452 | arn | K1 (control: v4.0b with EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (528 s) | clean | yes |
| 2453 | arn | A1 (control minus EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (523 s) | clean | yes |
| 2454 | arn | K2 (control: v4.0b with EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (526 s) | clean | yes |
| 2455 | arn | A2 (control minus EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (521 s) | clean | yes |
| 2456 | arn | K3 (control: v4.0b with EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (512 s) | clean | yes |
| 2457 | arn | A3 (control minus EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (524 s) | clean | yes |
| 2458 | arn | K4 (control: v4.0b with EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (535 s) | clean | yes |
| 2459 | arn | A4 (control minus EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (530 s) | clean | yes |
| 2460 | arn | K5 (control: v4.0b with EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (512 s) | clean | yes |
| 2461 | arn | A5 (control minus EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (526 s) | clean | yes |
| 2462 | arn | K6 (control: v4.0b with EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (518 s) | clean | yes |
| 2463 | arn | A6 (control minus EDEN_HEAP_KEEP_ARENAS=1) | T191 | standard | script end (526 s) | clean | yes |

## What each kit tested, and what it showed

**MEMT, 23 Nov, 4 v 4: `EDEN_DESCRIPTOR_START_DIV=8`.** The rule's word is **LEAD**. M's largest free block after
the load sat above its round's control in 4 of 4 rounds, by +2, +13, +3 and +0.5 MiB; WIN was blocked because round 1
had one more reading at 1 MiB or less at the black in M. The switch did what it says (both descriptor queues stopped at
half size: 15 MiB less host memory) with no cost seen; 8 of 8 ran to the script end. The second read: the 4 of 4 holds
only in the window fixed before the run; nearby windows give 2 or 3 of 4. Not for the play file.

**A1S, 24 and 25 Nov, 15 starts: which of nr1's A1 four switches makes it slower?** Each member alone, twice, against
five interleaved controls. **Fence balanced (`EDEN_GPU_FENCE=balanced`) is named: HARM**, field 16.23 and 16.32 against
controls of 18.52 to 19.13 fps (-2.54 of A1's -2.70). MME native, swap all pools and the L1016 timing sleep showed no
speed change at the size the kit can see. The timing sleep is a RETIRE CANDIDATE (thread CPU 67.6 against 67.8 ms/s
without it). A1's after-load loss is not explained by the singles (they sum to -0.01 against -1.42). 15 of 15 ran to
the script end, no crash.

**ARN, 25 Nov, 6 v 6 (K A K A ...): v4.0b without `EDEN_HEAP_KEEP_ARENAS=1`.** **HOLD: NEVER ACTED**: without the line
the heap gave back 0 arenas in every heap-growth line of all 12 starts. Free block after the load: median 17.5 MiB with
the line, 15 without (the controls alone ran from 10 to 58). Town 13.27 against 13.15 fps. No crash, hang or lost wait.

## What it does not show

- Whether MEMT's small gain is the switch or noise (4 rounds; the effect is at most 15 MiB).
- Whether fence balanced costs more after the load than two starts show, or what explains A1's after-load gap.
- Whether `EDEN_HEAP_KEEP_ARENAS` matters in a long session (this route is about 10 minutes). The 25 Nov
  recordings (A1S 11 to 15, ARN) were covered by an on-screen panel; these kits' words are log-based.
- No play setting changes from these kits.

## Where the verdicts come from

MEMT: the kit's read and its second read (HOLDS WITH FIXES). A1S: the kit's own reader (starts 1 to 10, 24 Nov) and
the 25 Nov report-back for all 15 (numbers from second-checked reads). ARN: the 25 Nov report-back. One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
