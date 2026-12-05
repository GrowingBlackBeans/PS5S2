# run2516-t221pc-ss1-load

Whole-game shader set builds on a test copy of the caches, and the proof starts that check the built store is kept on the next boot.

- **Kit:** t221pc
- **Arm:** SS1 (set start 1)
- **Build:** T221p
- **store_at_boot:** prep_377ded68 new (0)
- **Route:** route-field.txt
- **Date:** 2026-12-02
- **Result:** never reached gameplay (by design). T221p's own store prep_377ded68 booted new (0 pipelines); the pass took 39,435 of 78,789 keys (39,424 kept, 11 failed) in 7,767 s and stopped at its time cap with 39,354 left: PARTIAL.
- **Counted:** no (store-building start: the shader pass runs at the title screen for the whole start, so it never reaches gameplay (by design))
