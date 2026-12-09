# run2594-t217d-nw-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217d
- **Arm:** N-w (new store, cold driver cache)
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** script stopped at a wait it never met (581 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** N-w: the T203 seed without its T217 store, so a new empty store and no driver cache. Store: prep_c7869791 new (0 pipelines) (gate 0). Save load 74.6 s; the load mark (line 92) at 285.9 s; town load 170.3 s; worst frame 23,871 ms.
- **Counted:** yes
