# run1430-fps177-P1-play

Part of the 13 Nov load kits on T175 and T177: whether the load fixes get a start through the big load, plus a boot A/B and a frame-rate test in the area past the field.

- **Kit:** fps177
- **Arm:** P1 (play candidate lines)
- **Build:** T177
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 257 s
- **script:** route-field-to-past-field.t175-stand.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field with a 33 s stand before the gate
- **Date:** 2026-11-13
- **Result:** Stand route. Died at the load (257 s) on a graphics out-of-device-memory error on the Vulkan worker, a different way to die at this load.
- **Counted:** yes
