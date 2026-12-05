# run2116-g13-M3a-load

One start of the regrouped batch C (T197M, handheld, short stand route): a control or a mix of one to four test switches, in a chunk of two or three starts.

- **Kit:** batch-c
- **Arm:** M3a (mix M3: WA+GW+XO, page walk ahead, write-back skip, JIT x64 options), chunk g13
- **Build:** T197M
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 412 s
- **script:** route-field-to-past-field.short-stand.txt
- **available_vram_gib:** 6.00
- **Route:** short-stand route: the standard route's field walk and big load, then a shorter stand in the town
- **Date:** 2026-11-20
- **Result:** Longest memory wait 8793 ms at the late spot (load+161 s, two threads), a 9.1 s frame at load+174 s and a Hang watch event at load+170.4 s. Back to 12 fps in 96 s, 2384 frames. Fits GW at least as well as WA. Place 1 in its chunk. Field 18.35 fps, back to 12 fps in 96 s, 2384 frames in 190 s, 27.7 s under 1 fps, longest memory wait 8793 ms. Ran to script end; no crash, no lost memory wait.
- **Counted:** yes
