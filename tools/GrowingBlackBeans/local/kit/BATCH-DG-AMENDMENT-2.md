# Batch DG, amendment 2: two desk tools fixed, no rule changed (2026-12-03 19:00 UTC, before start 4)

Found while importing starts 1 and 2 of the first sitting. Neither changes an arm, a number or a call.

1. **The import compared the env in order** (`automation/batch-dg/import-run.py`, copy before: `import-run.before-order.py`).
   The runner writes `EDEN_TEST_BOOT` last, after DG's line added on both sides (`EDEN_UP_FAULT_LOG=1`); the folder has
   it before. Same 173 lines, other order, and the app reads env.txt by name. The import now compares the lines as a
   set (each once). DG is the first batch with a line on both sides, so no earlier batch is affected.
2. **No DG control could be eligible** (`batch_kit.py`, copy before: `batch_kit.before-dgbase.py`). The scorer counts a
   control only if its env differs from the alpha's by at most one line (swap-ahead 2048); DG's controls also carry
   `EDEN_UP_FAULT_LOG=1`, two lines. For a batch with lines on both sides (`BASE`), the kit now scores against the
   alpha's env plus those lines. runM1DG-01-C1 reads "eligible control True" after it, False before. L6 re-reads byte
   for byte, and 9B and DG check OK.

Starts 1 and 2 (first sitting) are imported and check as written: the cs1 boot in both, settings as written.
