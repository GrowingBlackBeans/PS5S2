# run2082-g01-C2a-load

One start of the regrouped batch C (T197M, handheld, short stand route): a control or a mix of one to four test switches, in a chunk of two or three starts.

- **Kit:** batch-c
- **Arm:** C2a (mix C2: FB+XO+KG+UR, framebuffer skip, JIT x64 options, keep GPU frames 300, upload runs), chunk g01
- **Build:** T197M
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 411 s
- **script:** route-field-to-past-field.short-stand.txt
- **available_vram_gib:** 6.00
- **Route:** short-stand route: the standard route's field walk and big load, then a shorter stand in the town
- **Date:** 2026-11-19
- **Result:** The measure shows 0.0 s under 1 fps, but there was a 13.3 s gap between 5 s lines and a 9.4 s frame, so this is a measuring gap, not a gain. KG printed no count line here. Place 2 in its chunk. Field 18.70 fps, back to 12 fps in 51 s, 2916 frames in 190 s, 0.0 s under 1 fps, longest memory wait 4043 ms. Ran to script end; no crash, no lost memory wait.
- **Counted:** yes
