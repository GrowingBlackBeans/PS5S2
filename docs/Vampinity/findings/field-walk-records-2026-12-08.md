# The field walk builds shaders on 12.40 too, when the records are missing

*8 Dec 2026. From logs already in the corpus (runs/Vampinity and runs/GrowingBlackBeans); nothing new was run for it.*

The quiet field walk on our 12.40 console comes from the console's own shader records, not from the firmware. With the
records missing, the same console builds as many shaders on the walk as a 13.60 console does.

## How it was counted

Each start's `eden_log.txt` has a line every 10 s: `Runtime pipelines in the last 10 s: N built`. The numbers below are
the sum of N over the whole log. The per-build lines (`Graphics pipeline built on the GPU thread ...`) are not used for
the totals: the log keeps at most 400 of them a start, and fast builds don't get one.
"Records" is the first `N records read (N own ...)` line of the boot's shader preparation: the records the boot uses to
prepare shaders before play.

## The starts

All on the alpha's build (01.219.028), the same translation (`src7f9773...`, 418 files) and the same store name
(`prep_5093ab9e`), base PS5, handheld 1x.

| Console | Starts | Route | Records at boot | Shaders built (whole log) |
|---|---|---|---|---|
| ours, 12.40 | run1590, 1591, 1604, 1607, 1613, 1615, 1616 | our field route (`route-field-to-past-field.works-run1397`) | 6,656-7,816 | **2 each** |
| ours, 12.40 | run2500, 2502-2506, 2508 | GBB's field route (`field-to-past-field`, `c4fada64155f`) | 0 | **1,150-1,381** |
| ours, 12.40 | run2509, 2510 | GBB's field route | 1,214 | 86-120 |
| ours, 12.40 | run2498, 2499 | GBB's field route | 671 (store prepared again at boot) | 450-605 |
| GBB's, 13.60 | L4P controls C1-C12, RT controls C1-C8 | GBB's field route | 3 | **1,315-1,371** |
| ours, 12.40 | run1637, 1638 (first start of the alpha, empty store) | new game route | 0 | 914-928 |

run2495 (0 records, 3 built) is left out: its log ends at 58 s.

## What it shows

- The firmware is not what keeps the walk quiet. Our 12.40 console with 0 records builds 1,150-1,381 shaders on GBB's
  route, the same range as his 13.60 controls with 3 records.
- The records are. 1,214 records cut the builds to 86-120; about 6,600 records from weeks of play cut them to 2.
- So "on 12.40 the walk builds no shaders" is true for our console as it is, not for 12.40 in general. A test that wants
  a quiet walk needs the records, on either firmware.

## Not covered

- Hitch size: this counts builds, not how long each one stalls the frame.
- The two routes on our console differ (our own field route for the quiet starts, GBB's for the rest). The 0-record and
  1,214-record starts are on GBB's route, the same as his controls.

## Correction

Our reply in discussion 2 on 8 Dec gave smaller numbers (267-300 for our 0-record starts, 432 for the first start).
Those counted the per-build log lines, which stop at 400 a start. The totals above are the full counts. The conclusion
is the same. The correction is also posted in the thread:
https://github.com/Vampinity/GreenHatBoy/discussions/2#discussioncomment-20233576
