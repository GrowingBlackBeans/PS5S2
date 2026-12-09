# run2615-t217f-nw-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217f
- **Arm:** NW (warm-up, new store, cold), 300 s
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** time limit (303 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** NW at 300 s: a new empty store and no driver cache. Save load 66.8 s; the load mark at 247.6 s; the 300 s time limit ended inside the cold town load (52.8 s or more, still black at the end); 5 give-ups in the town window (10 in the run); worst frame 19,734 ms. The guard read the cut load as a stall, so the sitting ended here.
- **Counted:** no (cut by the 300 s time limit inside the cold town load; the guard ended the sitting and NW was re-run at 600 s as run2616)
