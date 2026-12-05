# run1416-ab175-C3-control

Part of the 13 Nov load kits on T175 and T177: whether the load fixes get a start through the big load, plus a boot A/B and a frame-rate test in the area past the field.

- **Kit:** ab175
- **Arm:** C3 (control)
- **Build:** T175
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 258 s
- **script:** route-field-to-past-field.t175-stand.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field with a 33 s stand before the gate
- **Date:** 2026-11-13
- **Result:** Control. Died at 258 s on an uncaught failed 8.3 MiB request in the GPU copy engine's scratch space, on the graphics thread. It arrived at the load earliest (178.7 s).
- **Counted:** yes
