# run2595-t217d-n1-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217d
- **Arm:** N1 (warm driver cache)
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** script stopped at a wait it never met (466 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** N1, warm driver cache. Store: prep_c7869791 new (0 pipelines) (gate 6). Save load 24.3 s; the load mark (line 92) at 164.8 s; town load 16.2 s; worst frame 3,084 ms.
- **Counted:** no (store gate 6: the store opened 'new (0)' again for the same name (T217 keeps no records from an empty first start); not judged for the store, its town load stands as a warm-driver-cache number)
