# run2512-t191s-set-load

Whole-game shader set builds on a test copy of the caches, and the proof starts that check the built store is kept on the next boot.

- **Kit:** t191s
- **Arm:** S1 (set start 1)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e new (0)
- **Route:** route-field-to-past-field.works-run1397.txt
- **Date:** 2026-12-01
- **Result:** never reached gameplay (by design). The set pass took 40,049 of 77,557 keys (40,042 kept, 7 failed) in 7,757 s and stopped at its time cap with 37,508 left: PARTIAL. The store booted empty (0 pipelines) and held 41,187 records after.
- **Counted:** no (store-building start: the shader pass runs at the title screen for the whole start, so it never reaches gameplay (by design))
