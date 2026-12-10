# The night after L7W: batch L4P, lane 4's six partner units, each alone

One plan, one `--go`, 36 starts, **about 7 h** (L4B took 11.3 min a start, restore included). `l4p-01-36.json`
(sha1 f4b0c4f31b27) is batch L4P in frozen order: 12 controls and 4 starts of each of 6 arms, each arm one unit
taken out alone. Rules: `sessions/2026-11-22/findings/phase4/BATCH-L4P-RULES.md` (sha1 7d8ffc0a68fc, frozen
1 Dec 20:23 UTC). Route c4fada64155f, the same bytes as every field batch. The control env is byte-identical to L4S's.

| arm | taken out |
|---|---|
| a | PIPELINE_MEMORY_GATE_MIB, _MS, _WORKERS |
| b | UP_KEEP_BOOT_PIPELINES, _FLOOR_MIB |
| d | UP_FIRST_START_LIST_WRITE |
| e | UP_DRIVER_CACHE_EVERY |
| f | UP_IR_FREE_RUNTIME |
| g | UP_FRITCHII_WIDEAFF |

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), or at a hang.
If it stops, don't start again: bring the result over.

## Before you start
- **L7W's result is off the Pi and copied over** first (`automation/batch-l7w/RUN.md`).
- Nothing else, if you haven't played since L7W: the field save is still the newest entry. If you played: import the
  field save again from `save-exports/field-to-past-field/`.
- The app's menu settings stay the control's (handheld, 1x). The app is closed fully from the home screen.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. No reboot unless the console froze since L7W.
2. Copy into `runner-31ace18/` on the Pi: **`l4p-01-36.json`** (new, in this folder). Everything else is unchanged.
3. On the Pi:
       python3 auto-run-wait.py l4p-01-36.json                                                      # prints, sends nothing
       python3 auto-run-wait.py l4p-01-36.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
4. In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-l4p-01-36 folder>`, then copy the folder
   into `automation/batch-l4p/` (by stick, as before).

**If the night has to end early:** after start 18 every arm has 2 starts and there are 6 controls. Stop it between
starts; the rest (19-36) runs the next night as its own plan, in the same order.

## After (desk)
    python3 -I automation/batch-l4p/after.py PKG automation/batch-l4p/<auto-...> ~/Desktop/work/gbb-tools/stk
the copy checks, the import, each start's check and the read (`read-L4P.txt`), stopping at the first problem, as for
L4S. Then the call per BATCH-L4P-RULES.md "The calls": a unit that moved alone on its group's open number carries it.
