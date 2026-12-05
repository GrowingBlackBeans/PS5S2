# run2324-t203s-proof-PC1-load

The whole-game shader store kit, first pass (22 Nov): a keep start on T191, the set pass on T206, a reuse check on T206 and a proof start on T191.

- **Kit:** t203s
- **Arm:** PC1 (proof start, T191)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** script_end, 524 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-22
- **Result:** ran to the script end, clean; T191 still reused its own store prep_5093ab9e (78,740 pipelines) after the pass, with the same byte sizes in the store lists.
- **Counted:** yes
