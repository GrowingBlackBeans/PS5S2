# L5S sitting 2: m3, m4, m5 alone (read 10 Dec 2026)

**Batch:** L5S2, lane 5's m mix split line by line, sitting 2 under amendment 1 (sha1 f89b53c13b86). Rules
`BATCH-L5S-RULES.md` (a27ba0d045be), plan `l5s2-01-36.json` (d151db045cf4), order
`CsCaCbCdsCsCbaCdsCCsdCabCsCsdCbCaCsC`.
**Where:** alpha T186, base PS5 13.60, handheld 1x, warm field route (`field-to-past-field.txt`), the runner.
**Result folder:** `auto-20261209-211504-l5s2-01-36` (21:15 → 04:14, 419 min). Read: `read-L5S2.txt`
(`automation/batch-l5/after.py PKG RESULT STK --batch L5S2`).

## The sitting
- 36 of 36 back, every one `script done`. Every start restored its own copy, checked against its SHA-256 list. No start
  in the FAST state, no runner notes, no crash, no empty file. env.txt back as it was.
- Boots as the rules say: controls on ws2 (prep_5093ab9e, 3 own, Total Pipeline Count 4); s on `l5-s` (same name, 1
  own, count 1); m3 `l5s-m3` prep_664c116a, m4 `l5s-m4` prep_f6c3088f, m5 `l5s-m5` prep_b90262c0 (1 own, count 1). All
  80,770 known, 0 left to prepare.
- 16 of 16 controls eligible (13 needed), 8 of s (6 needed). Proof: each single's line is echoed in every control and
  in no start of that single.

## The calls (each single, 4 starts, against s's 8; two-sided permutation, p < 0.01 on any of the seven)

| single | line taken out | call | lowest p against s |
|---|---|---|---|
| m3 (a) | `EDEN_NX2_TRANSCODE_KEEP_MIB` | **quiet** | 0.36 (after-black window worst) |
| m4 (b) | `EDEN_GMMU_SPARSE` | **quiet** | 0.23 (room at the black, 894-1,235 against 958-1,361 MiB) |
| m5 (d) | `EDEN_PS5_LAZY_PRESENT` | **moved** (memory) | 0.0020 |

**m5's numbers against s (s's range in brackets):**

| number | m5 | s | p |
|---|---|---|---|
| seconds under 16 MiB | 48-116 | 14-32 | **0.0020** |
| load, s | 28.6-33.3 | 18.4-27.2 | **0.0020** |
| worst frame after the black, ms | 4,555-9,488 | 1,212-7,176 | **0.0061** |
| graphics refusals | 13-46 | 0-33 | 0.016 |
| room at the black, MiB | 1,004-1,091 | 958-1,361 | 0.049 |
| field walk fps | 18.57-19.50 | 18.68-19.59 | 0.78 |
| after-black window worst, ms | 94.0-95.9 | 93.4-95.6 | 0.51 |

Distinct failed images 3-12 against 0-4 (p 0.008, reported beside the tries). So this is **not "retries moved, not
memory moved"**: three numbers moved, the failed shapes with them. Against the controls (reported, not tested) the
same five memory numbers sit at p 0.0002-0.007.

- **Direction:** out is worse. With `EDEN_PS5_LAZY_PRESENT` taken out, the load at the black runs about 10 s longer,
  the pool sits under 16 MiB two to four times as long, and the worst frame after the black is longer. Speed on the
  walk and after the black doesn't change.
- **By the rules:** the line **does work on this route**. Nothing changes in the play settings, and a single isn't split
  further.
- **Against L5's m mix** (all six lines out: room 835-1,057 MiB, refusals 27-44, load 31-34 s): m5 alone comes close on
  load and refusals and stays above the mix on room. Most of m's move is m5's. Whether m6 adds to it is sitting 3's
  question.
- **The written expectation was wrong.** The rules expected one or two of m1-m3 (the cache sizes) to carry m's move,
  with m4-m6 "quiet more likely than not". m1-m4 are quiet and m5 moved. Saying so, as the rules ask.
- **Chance:** a false move is a single that moves on one number near 0.01. m5 moved on three numbers, two at the floor a
  4-v-8 test can reach (0.0020) and one at 0.0061, in line with the controls. Not that case.

**s against the controls:** quiet on all seven again (lowest p 0.35, load). A title-built store still boots and runs like
ws2.

## Vampinity's #102 points, checked here
- m2 (sitting 1) "sits at the bottom of s's range, two of four below it": noted. Sitting 2 can't add to it (each sitting
  reads only its own s).
- After-black window worst: the kit's rule is still to be written into the reply (which windows count).

## What's next
Sitting 3: m6 and r1 (amendment 1), once `build-m6-r1.json` is built and both stores are proved. The question the 9 Dec
brief left for Saturday (what if no m single moves) no longer arises for m; it can still arise for r.
