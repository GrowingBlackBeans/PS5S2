# run1429-fps177-K1-keep

Part of the 13 Nov load kits on T175 and T177: whether the load fixes get a start through the big load, plus a boot A/B and a frame-rate test in the area past the field.

- **Kit:** fps177
- **Arm:** K1 (play candidate lines plus keep-remade textures)
- **Build:** T177
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 260 s
- **script:** route-field-to-past-field.t175-stand.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field with a 33 s stand before the gate
- **Date:** 2026-11-13
- **Result:** Stand route. Died at the load (260 s) on a failed heap request (std::bad_alloc) on the graphics thread.
- **Counted:** yes
