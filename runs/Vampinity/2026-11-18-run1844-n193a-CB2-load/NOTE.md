# run1844-n193a-CB2-load

One start of the 18 Nov blocks on the load route (handheld): an unset control on T191 or T193, or a control or G6 start of the G6 pair on T191.

- **Kit:** t191-t193-blocks
- **Arm:** CB2 (control, T193 block a)
- **Build:** T193
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 509 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the field, one big load into the area past the field, then a stand and short walk there
- **Date:** 2026-11-18
- **Result:** Longest memory wait 4.5 s, no hang report. The longest stall at the load of all 24 starts (26.0 s under 2 fps, black 40.4 s) and the worst stop in the short walk after the load (about 10 s at 0 to 3 new pictures a second, worst frame 4.75 s). The T191 starts of the same blocks stayed at 0.12 to 0.92 s in that stretch.
- **Counted:** yes
