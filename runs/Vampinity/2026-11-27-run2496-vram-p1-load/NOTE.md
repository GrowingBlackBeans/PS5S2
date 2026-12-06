# run2496-vram-p1-load

Batch D warm-up starts, the GPU memory test and the heap and store probes (27-29 Nov).

- **Kit:** vram
- **Arm:** step 1: T191 with param.json category 65536
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78758)
- **ending:** crash, 43 s
- **script:** route-wg-town-long.txt
- **available_vram_gib:** 2.39
- **Route:** town route with a long stand (the standard route, END at 1,200 s)
- **Date:** 2026-11-27
- **Result:** Available VRAM 2.39 GiB at boot; crash 43 s in: std::bad_alloc on nx2:vdec.
- **Counted:** no (never reached gameplay (crashed 43 s in); its one measure, the Available VRAM line at boot, was read)
