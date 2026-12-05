# run2501-t217p-k1-load

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** t217p
- **Arm:** store probe: T217 on a test copy of the caches (LK's lk-k1 env)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ending:** time_limit, 307 s
- **script:** route-lk-crawl.txt
- **available_vram_gib:** 6.00
- **Route:** short gate walk (lk)
- **Date:** 2026-11-28
- **Result:** verdict DAMAGE: 'store prep_c7869791 reused (78758)' at 5.6 s, then at 10.6 s 1 of 671 records translated differently and everything was prepared again (on the test copy). Ran to the 300 s limit.
- **Counted:** yes
