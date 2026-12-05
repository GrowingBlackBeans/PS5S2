# run1733-l193n-NB1-load

One start of the 16 to 17 Nov batches on the load route (handheld): an entry-check control, a JIT-table arm, a never-run switch group or a control, mostly on the T191 binary.

- **Kit:** list193-n1
- **Arm:** NB (group M02, EDEN_NX2_MEMORY_GB=10)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** restart, 358 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the load route: the field, one big load into the area past the field, then a stand and short walk there
- **Date:** 2026-11-17
- **Result:** The game never got to its first screen: with the 10 GiB layout the game wrote to unmapped memory, stopped itself, retried once and the app went back to its own home screen after 358 s. No crash file. The queue stopped here and the other seven planned starts of this batch did not run.
- **Counted:** no (The game never reached its first screen with this switch, so the start is not counted as a measure (it is the finding that the switch is harmful).)
