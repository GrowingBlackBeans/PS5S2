# run2306-pw191-p6-P6-load

One start from the park wait kit or the first two starts of the never-run kit: docked on T191 with play settings v4.0b, on the play store.

- **Kit:** pw191
- **Arm:** P6 (round 6 arm: control + EDEN_UP_L1639_PARK_WAIT=1, park wait; standard route)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** crash, 214 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-21
- **Result:** The run ended in a crash after 214 s, about 20 s after the load mark in the big load (SIGSEGV on the GPU back thread; the crash report has no symbol for the address). The rule counts any arm crash, so this fails the harm rule. Park wait had acted (8 lines of 600 waits, 1,772 waits parked). Its field speed was 22.27, but it is not counted, and there are no data after the load. The same address was seen once before without park wait (15 Nov). No cause is shown.
- **Counted:** yes
