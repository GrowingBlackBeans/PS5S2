# Batch DG, amendment 1: the runner's freeze limit for the clean-seed load (2026-12-03 18:59 UTC, after start 3, before start 4)

The rules (`BATCH-DG-RULES.md`, sha1 e77a8ba06aab) expect the clean seed's gate load to run "near D's two and a half
minutes", with longer stalls than the warm route. On 3 Dec the first sitting (`auto-20261203-111334-dg-01-16`) ran
three starts:

| start | longest guest wait for the GPU thread | longest 5 s window's worst frame | end |
|---|---|---|---|
| 1, runM1DG-01-C1 | 25 s | 34.8 s | script done |
| 2, runM1DG-02-G1 | 20 s | 29.0 s | script done |
| 3, runM1DG-03-C2 | 30 s | 36.5 s | **stopped by the runner as a FREEZE** at 374.7 s, 137 s after the black |

The runner calls any guest wait of 30 s or more a freeze and stops the batch. The app was not hung: its log goes on
past the stop with pipelines still being built on the GPU thread (the clean seed's long load), and starts 1 and 2
went through the same stalls and finished the route. Both of them booted as the seed requires (80,770 known, 0 own
records, Total Pipeline Count 0, no driver cache loaded).

**What changes, from start 4 on:**
1. **The runner's freeze limit is 90 s for this batch** (`--freeze-wait 90`, new 3 Dec; the default stays 30 s for
   every other batch; runner tests 47 of 47). A real hang still stops it: a guest thread that waits 90 s, a device-lost,
   no answer or no frames, as before. 90 s is three times the longest stall that started finished.
2. **Start 3 doesn't count** (stopped by the runner, not by the app) and **is rerun at the end**, as the rules have it
   for a start that doesn't count and didn't crash: the rest runs as `C3 C4 C5 G2 C6 C7 C8 C9 G3 G4 C10 C11 C12`
   (starts 4-16), then start 3 again. Its first try's files stay in the first sitting's result, kept aside, not imported.
3. **Two sittings:** starts 1-2 (3 Dec, first sitting) and the rest. Read with the sitting check
   (`sessions/2026-11-23/findings/sitting_check.py`) before the batch read, as for every two-sitting batch.

Nothing else changes: the same arms, copy (cs1), proofs, numbers and calls.
