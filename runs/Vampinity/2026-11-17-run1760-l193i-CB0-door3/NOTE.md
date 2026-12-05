# run1760-l193i-CB0-door3

One start of the 16 to 17 Nov batches on the load route (handheld): an entry-check control, a JIT-table arm, a never-run switch group or a control, mostly on the T191 binary.

- **Kit:** door-proof
- **Arm:** CB (control), proving start for the house-door route
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_stopped, 476 s
- **script:** route-indoor-door3.txt
- **available_vram_gib:** 6.00
- **Route:** a house-door route into a town building (proving start)
- **Date:** 2026-11-17
- **Result:** The walk reached the door of a town building and the on-screen prompt was visible, but the route's image check scored 14 of 100 against the 85 it needs, waited its 14 s and gave up. The script stopped at 476 s and the indoor part never ran. The route was then re-cut with a new check.
- **Counted:** no (A proving start for a route: its door check did not recognise the prompt, so the measure after the door never ran.)
