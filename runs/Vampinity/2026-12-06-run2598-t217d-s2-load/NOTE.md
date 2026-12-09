# run2598-t217d-s2-load

Why T217's field-to-town load was slow: new store v the T203 seed store, cold v warm driver cache, 600 s starts so the load can finish.

- **Kit:** t217d
- **Arm:** S2 (T203 seed store, warm)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ended:** script stopped at a wait it never met (492 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-06
- **Result:** S2: the T203 seed store RESET at boot ('1 of 1253 pipelines built at boot translate differently'), store gate 5, which ended block S (S3 never ran). Log side only: the load mark at 167.2 s, worst frame 4,095 ms. The recording was not of the console (the summary's 24.1 s town load is void), and the same file copy overlapped it.
- **Counted:** no (store gate 5 (the store reset at boot); the recording was not of the console and a file copy from the console overlapped this start)
