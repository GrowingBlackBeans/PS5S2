# run2614-t217s-ka-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217s
- **Arm:** KA (control, warm)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ended:** script stopped at a wait it never met (492 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** KA (warm control): the store RESET at boot ('1 of 1239 pipelines built at boot translate differently'), which ended the kit; the frame-wait starts never ran. Store: prep_c7869791 reused (78758 pipelines) (gate 5). Save load 30.2 s; the load mark (line 92) at 180.5 s; town load 18.3 s; worst frame 4,467 ms; 0 give-ups in the town window (2 in the run).
- **Counted:** no (store gate 5 (the store reset at boot); the frame-wait question was not judged)
