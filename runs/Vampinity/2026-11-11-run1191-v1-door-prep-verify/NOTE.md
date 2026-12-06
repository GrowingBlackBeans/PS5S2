# run1191-v1-door-prep-verify

One start of the T128/T129 kits (docked): a house-door or exit-route start testing one fix or one count mode, with its control or check start in the same kit.

- **Kit:** t129-prep
- **Arm:** V1 (fix on plus check: EDEN_UP_PREP_UNREAD_HANDLE=1 and EDEN_UP_PREP_UNREAD_HANDLE_VERIFY=1)
- **Build:** T128/T129
- **store_at_boot:** no store line in the log
- **ending:** script_end, 293 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** house-door route: new game, the house, through the door into the town, then standing
- **Date:** 2026-11-11
- **Result:** Reached the standing view. Check passed on the 4 pipelines it drew: 4 the same, 0 differ, 0 fresh read of a skipped word. It draws with the fresh translation, so its timing is like a control: 335 ms of pipeline time, door window 208.7 ms, standing fps 22.13.
- **Counted:** yes
