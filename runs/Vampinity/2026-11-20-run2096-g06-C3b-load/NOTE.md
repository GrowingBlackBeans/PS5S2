# run2096-g06-C3b-load

One start of the regrouped batch C (T197M, handheld, short stand route): a control or a mix of one to four test switches, in a chunk of two or three starts.

- **Kit:** batch-c
- **Arm:** C3b (mix C3: EF+BW+GW, end fail soft, bounded build wait 8, write-back skip), chunk g06
- **Build:** T197M
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 409 s
- **script:** route-field-to-past-field.short-stand.txt
- **available_vram_gib:** 6.00
- **Route:** short-stand route: the standard route's field walk and big load, then a shorter stand in the town
- **Date:** 2026-11-20
- **Result:** Longest wait 5717 ms, 25 percent above the controls' highest. Place 1 in its chunk. Field 18.50 fps, back to 12 fps in 57 s, 2833 frames in 190 s, 8.7 s under 1 fps, longest memory wait 5717 ms. Ran to script end; no crash, no lost memory wait.
- **Counted:** yes
