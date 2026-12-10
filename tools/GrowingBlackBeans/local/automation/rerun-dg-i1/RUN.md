# One sitting: DG's three control reruns, then I1's whole rerun (4 Dec)

21 starts, **about 4 h** (11-13 min a start, restore included). `dg17-19-i1-01-18.json` (sha1 926b2db2ff9f):
1. starts 1-3: DG controls 17-19 (runM1DG-17-C13, -18-C14, -19-C15), from **cs1**, freeze limit **90 s** (each entry's
   own `warm_copy` and `freeze_wait`);
2. starts 4-21: I1, all 18 in the frozen order, from **ws2** (the batch's `--warm-copy`), freeze limit 30 s.

Rules: DG amendment 3 (sha1 28ddd07eef8b), I1 amendment 2 (sha1 6927dab52874), both in
`sessions/2026-11-22/findings/phase4/`. Route c4fada64155f, as every field batch.

## Before you start
- **The console has been up at least two hours** since its last restart. After a restart the first starts missed the gate
  for 45 min (27 Nov) and over 2 h (3 Dec); why is still open. Don't restart it before this sitting unless it froze.
- DG's 4-16 result is off the Pi (done). The field save is the newest entry; menu handheld 1x; the app closed fully;
  the USB stick out.

## On the Pi
1. Copy into `runner-31ace18/`: **`automation/runner-31ace18/auto-run.py`** (new: a test's own freeze limit, the plan key
   `freeze_wait`; 48 of 48 offline tests pass), and **`dg17-19-i1-01-18.json`** + `field-to-past-field.txt` from this folder.
   `auto-run-wait.py` is unchanged.
2. Print, then run (**`ws2` as the batch copy**; cs1 sits beside it in `warm-copies/`):

       python3 auto-run-wait.py dg17-19-i1-01-18.json --warm-copy ~/ghb-runs/warm-copies/ws2                # prints, sends nothing
       python3 auto-run-wait.py dg17-19-i1-01-18.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

   The print must list "3 test(s) restore from their own copy instead, beside ws2" (1-3: cs1) and
   "OWN FREEZE RULES: 3 test(s)" (1-3: 90 s).
3. **Watch the first I1 start (start 4).** If its runner note reads `wait_timeout line=92`, stop the sitting between
   starts and bring the result over: nothing more runs (I1 amendment 2).
4. In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...>`, then copy the folder into this folder.

**If the night has to end early:** the DG three come first, so they're in after start 3; stop between starts and the
I1 rest runs the next night from where it stopped.

## After (desk)
The result holds two batches; each batch's own after.py reads its own starts (the desk splits it).
