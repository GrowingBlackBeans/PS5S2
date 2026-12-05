# run1574-landfield-AL1-stats

One start of the 14 Nov T185 reading kits (the last two are T186): the arm and result are in the line below.

- **Kit:** t185-landfield
- **Arm:** AL1: frame ahead on plus a download-landing counting switch
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_stopped, 198 s
- **script:** zelda-worn-field-long.txt
- **available_vram_gib:** 6.00
- **Route:** the long field route from a worn-in save: field walks, a scripted fight and pause-menu cycles, no big load
- **Date:** 2026-11-14
- **Result:** Hung at about 109 s, in the black of the save load and before any gameplay; the run ended as a wait timeout at 198 s. No fence download had landed. The second read traces it to two internal locks taken in opposite orders when the counting switch is on with frame ahead on.
- **Counted:** no (Never reached gameplay: it hung in the save load before the first gameplay look.)
