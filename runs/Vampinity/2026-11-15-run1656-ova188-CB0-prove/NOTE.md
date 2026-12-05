# run1656-ova188-CB0-prove

One start of the 15 Nov part of the T188 test list (handheld, 1x, same save and shader store).

- **Kit:** hog-prove
- **Arm:** CB (control), proving start of the house-door route
- **Build:** T188
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_stopped, 449 s
- **script:** route-indoor-crash2.DRAFT.txt
- **available_vram_gib:** 6.00
- **Route:** the house-door route, first draft: a walk from the load to a town building's door, steered by the minimap
- **Date:** 2026-11-15
- **Result:** A proving start of the house-door route (first draft). The route stopped on the step that aims at the door (19 looks, 12 reads, timed out), the player character ran past the door and the "Open" prompt never showed in any picture. The game was slow there, not frozen. Black at the load 32.1 s. Ran 449 s; the read uses it only as a fourth control at the load.
- **Counted:** no (The route stopped at the door, before the indoor part it was meant to test; only the load part is used, as a fourth control.)
