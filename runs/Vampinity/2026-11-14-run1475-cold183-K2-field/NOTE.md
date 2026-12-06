# run1475-cold183-K2-field

One start of the early 14 Nov probe kits (handheld, 1x): frame-ahead variants, a shader cold start, guard probes or a graphics scale tier.

- **Kit:** cold-field
- **Arm:** K (cold: no graphics pipelines built at boot, shader set on, counting only)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 195 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Crashed 195 s in, 7.8 s after the big depth map, again with an out-of-device-memory stop, this time while closing a frame's command list. About 400 pipelines were built in play in the seconds before. Median 30.8 fps before it.
- **Counted:** yes
