# run2121-g14-M3b-load

One start of the regrouped batch C (T197M, handheld, short stand route): a control or a mix of one to four test switches, in a chunk of two or three starts.

- **Kit:** batch-c
- **Arm:** M3b (mix M3: WA+GW+XO, page walk ahead, write-back skip, JIT x64 options), chunk g14
- **Build:** T197M
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 411 s
- **script:** route-field-to-past-field.short-stand.txt
- **available_vram_gib:** 6.00
- **Route:** short-stand route: the standard route's field walk and big load, then a shorter stand in the town
- **Date:** 2026-11-20
- **Result:** A Hang watch event of the same kind and place as control CB11 (load+32.7 s). Place 3 in its chunk. Field 18.55 fps, back to 12 fps in 63 s, 2921 frames in 190 s, 9.8 s under 1 fps, longest memory wait 3723 ms. Ran to script end; no crash, no lost memory wait.
- **Counted:** yes
