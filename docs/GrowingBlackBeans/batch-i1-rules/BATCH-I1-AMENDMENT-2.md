# Batch I1, amendment 2: the whole batch is rerun (2026-12-04, before the rerun's start 1)

The rules (`BATCH-I1-RULES.md`, sha1 b850d5cfb460) and amendment 1 stand. The first sitting
(`automation/batch-i1/auto-20261203-151936-i1-01-18`, 3 Dec 15:19) ran just after a console restart: starts 1-17
stopped at the gate's wait (line 92) on the same frame and only start 18 met it, so it has 1 eligible control of the
5 the rules need. The same frame stopped the first launches after the restart before L7's redo sitting 2 (27 Nov). Its
cause is outside the app (script, env, menu file and field state all match L6's): a process fault, not a result.

What changes:
1. **The first sitting doesn't count, none of it** (start 18 included, so the batch is read from one sitting). Its
   files stay where they are and are not imported. What it showed is kept in
   `sessions/2026-12-03/findings/i1/GATE-MISSES.md`, reported, not counted: the pair probe (4 of 4 identical) and every
   arm's proof line.
2. **All 18 starts run again**, in the frozen order, into the same folders (runM1I1-01-C1 to -18-C6), from ws2 with the
   30 s freeze limit, after DG's three control reruns in the same sitting (DG amendment 3).
3. **Only after the console has been up at least two hours.** Why a restart makes the gate miss is still open (the
   user will look into it). If the first I1 starts' runner notes read `wait_timeout line=92` anyway, the sitting is
   stopped by hand and the result comes to the desk.

Unchanged: the arms, the order, the proofs, the numbers and the calls.
