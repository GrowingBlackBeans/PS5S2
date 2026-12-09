# run2597-t217d-s1-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217d
- **Arm:** S1 (T203 seed store, cold driver cache)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ended:** script stopped at a wait it never met (563 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** S1: the T203 seed store reused (78,758 pipelines), no driver cache. Store gate 0. Log side only: the load mark at 270.1 s (block N: 156-165 s), worst frame 30,187 ms. The recording was not of the console for this start (a wrong capture source), so the save load, town load, junk and stills are void; a file copy from the console over FTP also overlapped it.
- **Counted:** no (the recording was not of the console (every video read is void) and a file copy from the console overlapped this start)
