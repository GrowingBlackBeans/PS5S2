# run2394-micq-m1-ladder

Store and first starts of new builds (23-25 Nov): the whole-game shader set kit, the T212b mic ladder at the title screen, and plain starts of T213 to T216.

- **Kit:** micq
- **Arm:** M1 (mic ladder: EDEN_UP_MIC=1 + _TRY=3, _INIT=1, _WHY=1, _LOG=2)
- **Build:** T212b
- **store_at_boot:** prep_c7869791 reused (78757)
- **ending:** script_end, 260 s
- **script:** route-micq-m1.txt
- **available_vram_gib:** 6.00
- **Route:** title screen only, 150 s, no button press
- **Date:** 2026-11-23
- **Result:** the ladder ran all 14 steps: 8 gave exact zeros, 5 failed to open, 1 (foreground type 1, param 2) gave real samples. The silent state read 0x2 (another port has the device first) in every second of the 70 s hold. Nobody was at the pad.
- **Counted:** no (title-screen mic test: the route waits at the title screen and ends there by design, so it never reaches gameplay)
