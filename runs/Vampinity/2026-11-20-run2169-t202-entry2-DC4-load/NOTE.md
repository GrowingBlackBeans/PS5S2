# run2169-t202-entry2-DC4-load

Part of the reach-counter kit of 20 Nov: T202 on the standard route with a warm pipeline store, docked controls first, then counter starts docked and handheld (run2177 is the T203 store build start).

- **Kit:** t202
- **Arm:** DC (plain docked control, play settings v4.0b + the kit's two test lines)
- **Build:** T202
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 519 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** standard route (works-run1397): the field walk, the big load, the town with the short walk
- **Date:** 2026-11-20
- **Result:** Control. Ended at the script end (519 s). Back to 12 fps in 86 s, field 18.9 fps, load black 34.6 s, worst frame 8,045 ms. One Hang watch report (11 lines) inside the load stall (a 5,310 ms frame 61 s after the load): the GPU back held the texture cache lock, the GPU was idle and caught up, the start went on.
- **Counted:** yes
