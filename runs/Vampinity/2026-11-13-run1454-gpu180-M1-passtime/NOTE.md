# run1454-gpu180-M1-passtime

Part of the 13 Nov load kits on T179 to T181: whether a pre-load hold, packing sooner, the whole v3.9 candidate and a wait-driven reclaim get a start through the big load.

- **Kit:** gpu180
- **Arm:** M1 (pack-sooner base plus GPU timing and host zstd stream)
- **Build:** T181
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** script_end, 549 s
- **script:** route-field-to-past-field.t175-stand.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field with a 33 s stand before the gate
- **Date:** 2026-11-13
- **Result:** Through the load; ended at the script end (549 s) at about 15.0 fps in the area past the field. Built on the T181 binary although queued as a T180 test.
- **Counted:** yes
