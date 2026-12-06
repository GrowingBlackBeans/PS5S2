# run2036-t200-entry-DC1-load

Part of the keep-block kit of 19 Nov: the T200 build (docked, v4.0) with controls, keep, spare and heap-fix arms, then T199's entry and idle-submit starts.

- **Kit:** t200
- **Arm:** DC (plain docked control, play settings v4.0)
- **Build:** T200
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 321 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-19
- **Result:** Control. Three memory waits were lost at about 307 s and the last tries lost at about 317 s. The game crashed at 321 s on the first thread that lost (about 4 s later), in the no-input window after the big load. Nothing was holding blocks back.
- **Counted:** yes
