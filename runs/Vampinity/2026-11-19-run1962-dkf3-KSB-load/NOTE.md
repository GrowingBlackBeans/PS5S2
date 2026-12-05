# run1962-dkf3-KSB-load

Part of the docked keep-pass and park-wait kit of 19 Nov: docked, v4.0, one or both speed halves, T196 or T191.

- **Kit:** pair-cycles
- **Arm:** both halves together (park wait + keep-pass), first or second start of the cycle (cycle 3, start B)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 342 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard field route: the save loads in the field, the script walks to the gate, the big load starts, then a screenshot look and a stick push in the area past the field, ending about 300 s after the load mark
- **Date:** 2026-11-19
- **Result:** Crashed 342 s into the run: the app stopped itself after a graphics buffer was refused (out of device memory) on the GPU back thread, inside the test script's own screenshot look. Docked, T196. Read as the test-side crash kind: the pool was dry, but the look is not part of play.
- **Counted:** yes
