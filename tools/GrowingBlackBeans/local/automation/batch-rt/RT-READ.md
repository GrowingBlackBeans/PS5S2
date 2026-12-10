# Batch RT: the memory report thread alone. Read (5 Dec 2026)

Rules: `BATCH-RT-RULES.md` (sha1 94587af6c674, frozen before start 1). Sitting 2, 5 Dec 15:06 (sitting 1 was void:
the wrong save, `SITTING-1-VOID.md`). Read with `batch_kit.py read` (`read-RT.txt`), through `after.py`.

## The call: CONFIRMED
**z (`MEMORY_REPORT_THREAD` out) moved on the seventh number, z higher, as the rules' "confirmed":**

| | z (4) | controls (8) | p |
|---|---|---|---|
| after-black window worst, ms | 214.8-223.7 | 93.0-96.1 | **0.0020** |

p = 0.0020 is the smallest this design can give (every z start above every control).

**Every window, not only the median** (Vampinity's ask on D2): of the 5 s windows after the black, **173 of 173 in z**
had a worst frame over 150 ms (all four starts: 44/44, 43/43, 44/44, 42/42), against **5 of 350 in the controls** (1%;
at most 2 in one start). The stall is in every window, not a few long ones. Per start: `rt-windows-over-150.txt`.

So 9B's after-the-black stall is this line's. The correction to batch C's "no harm seen" stands, and the line's
verdict is **moved: keep on**. It was on in the control and stays on in the play settings. Nothing changes.

## Counted
- 12 of 12 starts: every one restored from ws2, booted warm (80,770 known, 3 own, Total Pipeline Count 4), and ran
  the settings as written. Proof that z took: the `EDEN_MEMORY_REPORT_THREAD=1` echo in all 8 controls and in no
  z start.
- 8 of 8 controls eligible. None FAST, none crashed. C4's log was cut at the close, after the window; it counts
  (amendment 2).

## The six numbers: quiet, as expected
| | z | controls | p |
|---|---|---|---|
| graphics refusals | 0-36 | 2-15 | 0.32 |
| at the black, MiB | 1,057-1,275 | 1,093-1,331 | 0.19 |
| s under 16 MiB | 6-40 | 12-48 | 0.57 |
| worst after the black, ms | 1,396-5,835 | 1,228-2,571 | 0.10 |
| load, s | 9.5-31.6 | 18.0-24.5 | 0.79 |
| field walk fps | 18.66-19.35 | 18.79-19.45 | 0.88 |

## Reported, not tested
- After the black, fps and the back's busy time per frame:
  - z: 13.2-13.9 fps, 38.9-40.1 ms busy;
  - controls: 13.9-14.1 fps, 36.3-38.6 ms busy.
  - So with the line out, play after the black is about 0.5 fps slower, with ~2 ms more of the back's frame busy, as
    in 9B's n.
- **An oddity to look at, not a finding:** two z starts loaded in 9.5 and 9.7 s, with 0 refusals. That is half of every
  control (18-24.5 s), and the other two z starts were slow (24.7, 31.6 s, Z4 with 36 refusals). Load isn't moved
  (p 0.79). Loads under 11 s: 41 of 1,324 warm alpha field-route runs in the corpus (about 3%, snapshot 2026-12-05-2).

## Expected (written before start 1) against what came
Expected "confirmed, z at about 215-230 ms against about 94; play after the black about 0.5 fps slower; the six most
likely quiet". All three as written.
