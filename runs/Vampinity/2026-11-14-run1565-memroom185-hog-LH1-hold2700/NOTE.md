# run1565-memroom185-hog-LH1-hold2700

One start of the 14 Nov T185 reading kits (the last two are T186): the arm and result are in the line below.

- **Kit:** t185-memroom
- **Arm:** LH1: CH plus a longer pack-before-the-load target (EDEN_UP_LOAD_HOLD_FREE_MIB=2700/512 instead of 2200/512)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** crash, 341 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk to the gate, the big load, then standing and a short walk in the area past the field
- **Date:** 2026-11-14
- **Result:** Black 75.2 s, then a crash 134 s after the load: the driver refused a buffer the size of a full 1080p frame twice (VK_ERROR_OUT_OF_DEVICE_MEMORY) while the picture was crawling.
- **Counted:** yes
