# run2105-g09-C1c-load

One start of the regrouped batch C (T197M, handheld, short stand route): a control or a mix of one to four test switches, in a chunk of two or three starts.

- **Kit:** batch-c
- **Arm:** C1c (mix C1: WA+CE+LP, page walk ahead, cheap evict test, list park), chunk g09
- **Build:** T197M
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 410 s
- **script:** route-field-to-past-field.short-stand.txt
- **available_vram_gib:** 6.00
- **Route:** short-stand route: the standard route's field walk and big load, then a shorter stand in the town
- **Date:** 2026-11-20
- **Result:** Longest memory wait 9436 ms (waits of 8.3 to 9.4 s on five threads ending at load+27 s), then a Hang watch event at load+35.9 s waiting for a cache lock, a kind no other start had. Place 1 in its chunk. Field 18.40 fps, back to 12 fps in 61 s, 2738 frames in 190 s, 17.1 s under 1 fps, longest memory wait 9436 ms. Ran to script end; no crash, no lost memory wait.
- **Counted:** yes
