# run2616-t217f-nw-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217f
- **Arm:** NW (warm-up, new store, cold), 600 s
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** script stopped at a wait it never met (539 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** NW at 600 s, the warm-up: a new empty store and no driver cache. Store: prep_c7869791 new (0 pipelines) (gate 0). Save load 68.4 s; the load mark (line 92) at 246.3 s; town load 166.4 s; worst frame 29,734 ms; 8 give-ups in the town window (16 in the run).
- **Counted:** no (the warm-up start, never counted for the frame-wait question by design)
