# run1622-all188-AN1-allnew

One start of the T188 kits of 15 Nov: the arm and the result are in the line below.

- **Kit:** t188-allnew
- **Arm:** AN1: CB plus HT plus 13 new switches (priority, staging cap, collector fixes, write filter, park wait, swizzle chunks and others)
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 222 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk to the gate, the big load, then standing and a short walk in the area past the field
- **Date:** 2026-11-15
- **Result:** Crashed about 31 s into the big load, in the black. The pool was full (largest free block 0 MiB); a game thread waited the full 10 s for a page, got none and crashed. The same kind of crash as the owner's earlier hand crashes on the previous build, so the class is older than this build.
- **Counted:** yes
