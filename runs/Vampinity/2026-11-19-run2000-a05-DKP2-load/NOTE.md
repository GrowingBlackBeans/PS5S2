# run2000-a05-DKP2-load

Part of the docked keep-pass and park-wait kit of 19 Nov: docked, v4.0, one or both speed halves, T196 or T191.

- **Kit:** keep-pass
- **Arm:** keep-pass alone (control + EDEN_UP_DJ_FEEDBACK_KEEP_PASS=1) (batch A start a05)
- **Build:** T196
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 340 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard field route: the save loads in the field, the script walks to the gate, the big load starts, then a screenshot look and a stick push in the area past the field, ending about 300 s after the load mark
- **Date:** 2026-11-19
- **Result:** Crashed 340 s into the run, 137 s after the load mark and 16.9 s into the 20 s screenshot look: the app stopped itself after a graphics buffer was refused. Very likely the look's own buffer, though the buffer size is not logged. Before that the game had been near-frozen since the load (0.09 fps after 100 s). Docked, T196. Field walk 23.0 new pictures a second.
- **Counted:** yes
