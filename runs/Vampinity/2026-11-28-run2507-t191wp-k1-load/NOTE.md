# run2507-t191wp-k1-load

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** t191wp
- **Arm:** store probe: T191W on a test copy of the caches (v4.0b + EDEN_UP_W_HEAP_RESERVE_FIX=1)
- **Build:** T191W
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** time_limit, 304 s
- **script:** route-lk-crawl.txt
- **available_vram_gib:** 6.00
- **Route:** short gate walk (lk)
- **Date:** 2026-11-28
- **Result:** verdict DAMAGE: 'store prep_5093ab9e reused (78758)', then 1 of 671 records translated differently and everything was prepared again (on the test copy). Ran to the 300 s limit.
- **Counted:** yes
