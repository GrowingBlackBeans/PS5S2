# run1842-n193a-CB0-load

One start of the 18 Nov blocks on the load route (handheld): an unset control on T191 or T193, or a control or G6 start of the G6 pair on T191.

- **Kit:** t191-t193-blocks
- **Arm:** CB0 (control, T193 block a)
- **Build:** T193
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 512 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the field, one big load into the area past the field, then a stand and short walk there
- **Date:** 2026-11-18
- **Result:** Throwaway control after the install of T193: longest memory wait 0.1 s, no hang report. A guest panic while closing.
- **Counted:** no (warm-up start right after the install, logged but not judged by the kit's own rule)
