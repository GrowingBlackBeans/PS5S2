# run2511-t191c-k1-load

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** t191c
- **Arm:** store probe: T191 on a test copy of the caches (v4.0b)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (671)
- **ending:** time_limit, 303 s
- **script:** route-lk-crawl.txt
- **available_vram_gib:** 6.00
- **Route:** short gate walk (lk)
- **Date:** 2026-11-29
- **Result:** T191 kept the store it found ('store prep_5093ab9e reused (671 pipelines)', no 'translate differently' line); the gate reads DAMAGE only because 671 is under its 78,707 floor. The copied store was already small before this start. Ran to the 300 s limit.
- **Counted:** yes
