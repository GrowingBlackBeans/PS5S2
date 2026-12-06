# run2515-t191s-p1r-load

Whole-game shader set builds on a test copy of the caches, and the proof starts that check the built store is kept on the next boot.

- **Kit:** t191s
- **Arm:** P1R (proof start, re-run)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78695)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-01
- **Result:** store KEPT: T191 reused the store its own pass built (78,695 pipelines), compared 1,138 of its own records at boot, no reset line. Ran the 300 s window to the time limit, no crash.
- **Counted:** yes
