# run2517-t221pc-ss2-load

Whole-game shader set builds on a test copy of the caches, and the proof starts that check the built store is kept on the next boot.

- **Kit:** t221pc
- **Arm:** SS2 (set start 2)
- **Build:** T221p
- **store_at_boot:** prep_377ded68 reused (39435)
- **Route:** route-field.txt
- **Date:** 2026-12-02
- **Result:** never reached gameplay (by design). Booted on SS1's 39,435 records; the pass took the remaining 39,354 keys (39,351 kept, 3 failed) in 6,220 s: COMPLETE, 78,789 records.
- **Counted:** no (store-building start: the shader pass runs at the title screen for the whole start, so it never reaches gameplay (by design))
