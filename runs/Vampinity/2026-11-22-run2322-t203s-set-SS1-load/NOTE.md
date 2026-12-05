# run2322-t203s-set-SS1-load

The whole-game shader store kit, first pass (22 Nov): a keep start on T191, the set pass on T206, a reuse check on T206 and a proof start on T191.

- **Kit:** t203s
- **Arm:** SS1 (set start: the whole-game shader set pass, T206)
- **Build:** T206
- **store_at_boot:** prep_c7869791 reused (3784)
- **ending:** script_stopped, 8783 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-22
- **Result:** the pass took 69,960 of 74,956 keys (69,956 kept, 4 failed) in 8,317 s and stopped itself at its 8,400 s limit with 4,996 left: store prep_c7869791 went from 3,784 to 73,744 records (677 MiB), PARTIAL. Lowest free memory in the pass 8,818 MB, no heap give-up, no Hang watch, no crash. The game then opened very slowly (60 fps at +183 s) and the 180 s title wait ran out, so the route never ran; the cause is not in the logs.
- **Counted:** no (never reached gameplay: the title wait ran out after the long pass, so the route never ran; its measure, the set pass, was read in full)
