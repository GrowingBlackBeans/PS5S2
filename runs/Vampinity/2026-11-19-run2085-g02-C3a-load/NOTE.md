# run2085-g02-C3a-load

One start of the regrouped batch C (T197M, handheld, short stand route): a control or a mix of one to four test switches, in a chunk of two or three starts.

- **Kit:** batch-c
- **Arm:** C3a (mix C3: EF+BW+GW, end fail soft, bounded build wait 8, write-back skip), chunk g02
- **Build:** T197M
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 415 s
- **script:** route-field-to-past-field.short-stand.txt
- **available_vram_gib:** 6.00
- **Route:** short-stand route: the standard route's field walk and big load, then a shorter stand in the town
- **Date:** 2026-11-19
- **Result:** Longest memory wait at the late spot (load+161 s) was 3641 ms, where controls wait up to 2.2 s. One of the two biggest stalls there. Place 2 in its chunk. Field 18.55 fps, back to 12 fps in 70 s, 2696 frames in 190 s, 20.8 s under 1 fps, longest memory wait 4917 ms. Ran to script end; no crash, no lost memory wait.
- **Counted:** yes
