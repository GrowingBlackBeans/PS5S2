# run1398-drain-ab-C1

Part of the 13 Nov pass and load kits: the before-play shader pass on T162 and T173, the drain A/B at the big load on T162 and T166, and five memory arms at the load on T173.

- **Kit:** drain-ab
- **Arm:** C1 (control, drain off)
- **Build:** T166
- **store_at_boot:** prep_5093ab9e reused (33661)
- **ending:** crash, 216 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the frozen route from the field to the area past the field, no stand before the gate
- **Date:** 2026-11-13
- **Result:** Fix off. Died in the load at 216 s with a memory fault on a game CPU thread: the pool was full and the thread read a packed piece of game memory.
- **Counted:** yes
