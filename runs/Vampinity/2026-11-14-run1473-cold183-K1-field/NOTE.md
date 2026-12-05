# run1473-cold183-K1-field

One start of the early 14 Nov probe kits (handheld, 1x): frame-ahead variants, a shader cold start, guard probes or a graphics scale tier.

- **Kit:** cold-field
- **Arm:** K (cold: no graphics pipelines built at boot, shader set on, counting only)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** crash, 212 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Crashed 212 s in, a few seconds after the big load into the area past the field, with an out-of-device-memory stop (the app's own terminate handler). The memory pool was full; a draw's request for a small block of shader inputs got nothing. About 400 pipelines were built in play in those seconds. Median 25.1 fps before it.
- **Counted:** yes
