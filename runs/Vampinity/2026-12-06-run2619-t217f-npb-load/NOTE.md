# run2619-t217f-npb-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217f
- **Arm:** P b (frame wait on)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (1297)
- **ended:** time limit (304 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** P b (frame wait on), warm. Store: prep_c7869791 reused (1297 pipelines) (gate 0). Save load 25.2 s; the load mark (line 92) at 171.1 s; town load 16.9 s; worst frame 1,764 ms; 0 give-ups in the town window (0 in the run).
- **Counted:** yes
