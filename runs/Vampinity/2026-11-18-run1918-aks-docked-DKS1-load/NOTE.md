# run1918-aks-docked-DKS1-load

One start of the keep-store kits (T196): a control or keep-pass + park wait, either handheld on the house-door route or docked on the field route.

- **Kit:** docked-first-pair
- **Arm:** DKS1 (docked keep-pass + park wait: EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1 and EDEN_UP_L1639_PARK_WAIT=1)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 259 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk, the big load, then a stand in the area past the field
- **Date:** 2026-11-18
- **Result:** Crashed after 259 s, inside the big load: an invalid memory access on a CPU core thread, at an address outside the app's own code, with the memory pool at 0 MiB free and two lost fault waits. Fps median 26, last 0 at the end. First keep-pass + park wait start of its batch.
- **Counted:** yes
