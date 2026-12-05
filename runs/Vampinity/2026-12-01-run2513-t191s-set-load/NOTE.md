# run2513-t191s-set-load

Whole-game shader set builds on a test copy of the caches, and the proof starts that check the built store is kept on the next boot.

- **Kit:** t191s
- **Arm:** S2 (set start 2)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (41187)
- **Route:** route-field-to-past-field.works-run1397.txt
- **Date:** 2026-12-01
- **Result:** never reached gameplay (by design). Booted on S1's 41,187 records; the pass took the remaining 37,508 keys (37,507 kept, 1 failed) in 5,837 s: COMPLETE, the store held 78,695 records.
- **Counted:** no (store-building start: the shader pass runs at the title screen for the whole start, so it never reaches gameplay (by design))
