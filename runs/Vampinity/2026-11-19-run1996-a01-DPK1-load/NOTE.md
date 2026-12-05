# run1996-a01-DPK1-load

Part of the docked keep-pass and park-wait kit of 19 Nov: docked, v4.0, one or both speed halves, T196 or T191.

- **Kit:** park-wait
- **Arm:** park wait alone (control + EDEN_UP_L1639_PARK_WAIT=1) (batch A start a01)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 298 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard field route: the save loads in the field, the script walks to the gate, the big load starts, then a screenshot look and a stick push in the area past the field, ending about 300 s after the load mark
- **Date:** 2026-11-19
- **Result:** Crashed 298 s into the run, 103 s after the load mark: a game CPU thread faulted right after a 10 s memory wait ran out (two such waits lost). The game drew no frame in its last 12.6 s. Docked, T191, first start after a fresh install. Black at the load 53.8 s; field walk 23.3 new pictures a second against 19.7 to 20.1 in the T191 controls.
- **Counted:** yes
