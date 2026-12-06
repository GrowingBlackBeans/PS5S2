# run1714-l191i-CB0-door2

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-door
- **Arm:** CB (control, proving start of the house-door route, take 2)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_stopped, 448 s
- **script:** route-indoor-door2.txt
- **available_vram_gib:** 6.00
- **Route:** the house-door route, take 2: a walk from the load to a town building's door and a press on the door's prompt
- **Date:** 2026-11-17
- **Result:** Second proving start of take 2. The route stopped when the check for the "Open" prompt at the door (line 148) timed out after about 350 s of script, 6 looks. Whether the player character stood at the door was not looked at; the later door read puts the failures of take 2 on the walk to the door. Black at the load 43.0 s; ran 448 s.
- **Counted:** no (The route stopped at the door check; no indoor part was measured.)
