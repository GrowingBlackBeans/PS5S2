# run1922-dks-DCB2-load

One start of the keep-store kits (T196): a control or keep-pass + park wait, either handheld on the house-door route or docked on the field route.

- **Kit:** docked-nine
- **Arm:** DCB2 (docked control)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 334 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk, the big load, then a stand in the area past the field
- **Date:** 2026-11-18
- **Result:** Crashed after 334 s: a control, nothing set. The graphics memory ran out on a screenshot-sized buffer (8,294,400 bytes) that the test script's own screen look asked for, our retry failed too, and the app stopped itself on the GPU back thread. A different crash from the two keep-pass + park wait ones.
- **Counted:** yes
