# run1455-gpu180-U1-nodepthupload

Part of the 13 Nov load kits on T179 to T181: whether a pre-load hold, packing sooner, the whole v3.9 candidate and a wait-driven reclaim get a start through the big load.

- **Kit:** gpu180
- **Arm:** U1 (big depth image's creation upload skipped)
- **Build:** T181
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 248 s
- **script:** route-field-to-past-field.t175-stand.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field with a 33 s stand before the gate
- **Date:** 2026-11-13
- **Result:** Died at the load (248 s) on a graphics out-of-device-memory error on the Vulkan worker, so skipping the 288 MiB upload did not save the load.
- **Counted:** yes
