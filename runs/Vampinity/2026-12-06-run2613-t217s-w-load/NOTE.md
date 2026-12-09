# run2613-t217s-w-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217s
- **Arm:** W (warm-up, T203 seed store, cold driver cache)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ended:** script stopped at a wait it never met (513 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** W, the warm-up: the T203 seed store, no driver cache; the capture was checked to be the console. Store: prep_c7869791 reused (78758 pipelines) (gate 0). Save load 67.3 s; the load mark (line 92) at 223.3 s; town load 163.3 s; worst frame 26,878 ms; 7 give-ups in the town window (17 in the run).
- **Counted:** no (the warm-up start, never counted for the frame-wait question by design; its town load is the cold-start number the kit's read uses)
