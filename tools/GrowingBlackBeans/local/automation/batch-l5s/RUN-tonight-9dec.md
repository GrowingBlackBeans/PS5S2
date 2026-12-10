# Tonight, 9 Dec: m3/m4 proved, m5 in the gap, and sitting 2 with two or three singles

The push the user asked for: if m5's store is ready, sitting 2 runs m3, m4 **and** m5 (36 starts, amendment 1), which makes
up a night (five L5S sittings, not six; the last on Sat 12). Each step says who does it. Pi steps are the user's.

| when | step | who |
|---|---|---|
| ~15:00 | m3/m4 build back: copy `auto-...-build-m3-m4` into this folder | you, then desk |
| at once | `proof.py PKG <it> STK`, then `--write` (m3, m4 into L5S-STORES.json) | desk |
| **by 16:00** | **Gate 1:** back by 16:00 and both proved, so start m5's store (`RUN-m3-m4.md`, "The gap": room first, 10 GB free) | you, Pi |
| ~20:25-20:30 | m5 back (a 16:00 start: 2 h 21, 1 h 46, 8 min as m1's): copy `auto-...-build-m5` in | you, then desk |
| at once | `proof.py PKG <it> STK`, then `--write` (m5) | desk |
| **~20:40** | **Gate 2:** m5 proved, so freeze with amendment 1; otherwise the pair as frozen (below) | desk, on your OK |
| 20:45 | if m5's build is still running: Ctrl-C it (no save is cut) and go with the pair | you, Pi |
| 21:00 | the sitting's plan to the Pi, print, `--go` | you, Pi |

## Gate 2, the freeze (desk, on the user's OK)

Three singles (m5 proved):

    python3 -I automation/batch-l5s/freeze.py PKG L5S2 --amendment 1          # checks; prints the 36-start order
    python3 -I automation/batch-l5s/freeze.py PKG L5S2 --amendment 1 --go     # writes BATCH-L5S-AMENDMENT-1.md, 36 folders, l5s2-01-36.json

The pair (m5 not built, not proved, or late):

    python3 -I automation/batch-l5s/freeze.py PKG L5S2           # checks
    python3 -I automation/batch-l5s/freeze.py PKG L5S2 --go      # 32 folders, l5s2-01-32.json

Either way `L5S2-frozen.json` records the rules' sha1, the stores', the plan's (and the amendment's, if used).

## On the Pi, 21:00

Copy the plan (`l5s2-01-36.json` or `l5s2-01-32.json`) and `field-to-past-field.txt` into `runner-31ace18/`, then:

    python3 auto-run-wait.py l5s2-01-36.json --warm-copy ~/ghb-runs/warm-copies/ws2          # print: sends nothing
    python3 auto-run-wait.py l5s2-01-36.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

(the same with `-32` for the pair). The print should list the copies ws2, l5-s, l5s-m3, l5s-m4 (and l5s-m5). None of
them is deleted before the sitting is read. Handheld.

**When it ends:** 36 starts at sitting 1's pace (373 min for 32) is about 7.0 h, so about 04:00. At the rules' 6.9 h for 32
it is 7.8 h, so about 04:45. Inside 05:00 either way, if it starts by 21:00. The pair: about 03:15.

## Thu 10 by day (either branch)

- **Three singles ran:** sitting 3 is m6 and r1, so build `build-m6-r1.json` (written, ca6ad217aa3b), as `RUN-m3-m4.md` says.
- **The pair ran:** sitting 3 is m5 and m6. With m5 proved, build m6 and r1 (`build-m6-r1.json`, one ahead). With m5
  not proved, build `build-m5-m6.json`.

## What happened (9 Dec)
m5 proved at ~20:35 (prep_b90262c0, run118). Amendment 1 frozen (sha1 f89b53c13b86); 36 folders, `l5s2-01-36.json`
(sha1 d151db045cf4). The user started the sitting at **22:00** (play time first; a warm start restores the whole cache,
so play doesn't touch it). Expected end about 05:00 (sitting 1's typical pace); about 05:26 if every start ran as slow
as sitting 1's slowest (487 s run + 232 s restore).
