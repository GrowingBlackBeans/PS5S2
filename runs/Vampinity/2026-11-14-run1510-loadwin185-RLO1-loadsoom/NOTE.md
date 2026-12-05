# run1510-loadwin185-RLO1-loadsoom

One start of the T185 kits of 14 Nov (handheld, 1x): a load-window arm, a frame-ahead on or off arm, a frame-wait cap or a chip-wait counter arm.

- **Kit:** loadwin
- **Arm:** RLO (RL plus a driver reserve and a retry of refused descriptor pools: RADV_PS5_INTERNAL_RESERVE_MIB=64, EDEN_UP_VK_OOM_RETRY=5)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 507 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through, graphics thread never waited. Black screen 29.0 s, 12.9 s under 1 fps. 9.0 fps from 45 to 70 s after the load began, 14.3 afterwards. A JIT thread waited 2.08 s, so it fails the stricter 2 s wait rule.
- **Counted:** yes
