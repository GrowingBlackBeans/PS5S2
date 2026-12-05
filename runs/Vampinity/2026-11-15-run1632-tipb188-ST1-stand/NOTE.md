# run1632-tipb188-ST1-stand

One start of the T188 kits of 15 Nov: the arm and the result are in the line below.

- **Kit:** t188-tips
- **Arm:** ST1: stand after the load, under the same squeeze (hitch trace on)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 256 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk to the gate, the big load, then standing and a short walk in the area past the field
- **Date:** 2026-11-15
- **Result:** Crashed 55 s after the load (SIGSEGV on a game core). Four game-thread memory waits were still open, the oldest 10.7 s; the largest free block was 0 to 4 MiB from about +20 s.
- **Counted:** yes
