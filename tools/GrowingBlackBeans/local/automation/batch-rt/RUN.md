# Batch RT: the memory report thread alone, a confirm in one sitting

One plan, one `--go`, 12 starts, **about 2.6 h** (11-13 min a start, restore included). `rt-01-12.json` (sha1
b3250e02bc5c) is batch RT in its order: 8 controls and 4 starts of z, `C z C C z C C z C C z C`. Rules:
`sessions/2026-11-22/findings/phase4/BATCH-RT-RULES.md` (sha1 94587af6c674, frozen 5 Dec 10:23 UTC, posted on D2). Route
c4fada64155f, the same bytes as every field batch. The control env is byte-identical to 9B's; z is the control minus
`EDEN_MEMORY_REPORT_THREAD=1`, nothing else.

**A test, not a removal:** nothing here changes the play settings. The line stays on whatever RT finds.

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), at a hang, or if
the app is mounted from anywhere but its own folder (`app_elsewhere`). If it stops, don't start again: bring the result
over.

## Before you start
- **The play sessions are done and their logs copied off** (runPlay9-ahead, runPlay9-bank): the runner's starts
  overwrite the main log.
- **Import the field save again** from `save-exports/field-to-past-field/` so it is the newest entry (after play it
  isn't). Keep a copy of your play save first.
- The app's menu settings stay the control's (handheld, 1x). The app is closed fully from the home screen.
- The USB stick is out of the console (or has no `PPSA98515` folder on it).
- **No console restart since the last good run.** After a restart the route misses the gate for 45 min to 2 h: if the
  console was restarted, wait about 2 h before starting.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder.
2. Copy into `runner-31ace18/` on the Pi: **`rt-01-12.json`** (in this folder).
3. On the Pi, the warm copy is **`ws2`**, as for 9B:

       python3 auto-run-wait.py rt-01-12.json                                                    # prints, sends nothing
       python3 auto-run-wait.py rt-01-12.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

4. When it's done: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-rt-01-12 folder>`, then copy the folder into
   `automation/batch-rt/` (by stick, as before).

**If the sitting has to end early:** stop it between starts and bring the result over. The rules want all 12 in one
sitting; a split sitting gets an amendment before the rest runs.

## After (desk)
    python3 -I automation/batch-rt/after.py PKG automation/batch-rt/<auto-...> ~/Desktop/work/gbb-tools/stk

The copy checks, the import, each start's check and the read (`read-RT.txt`), stopping at the first problem, as for 9B.
RT is the first batch tested on the **seventh number** (`after-black window worst`). The call, per the rules:
**confirmed** if the seventh moves with z higher (9B's stall is this line's; C's correction stands); **not confirmed**
sends 9B's stall to a halves split of the 38. Then a snapshot and a DELTAS entry, as for 9B.

## Sitting 2 (after sitting 1 was void, 5 Dec: see SITTING-1-VOID.md)
1. **Import the field save** from `save-exports/field-to-past-field/`. Check that it's the newest entry in the game's
   load list (the dirt path picture), not your play save. Keep a copy of your play save first.
2. Don't restart the console. Sitting 1 ended on a `fast_state` stop (the wrong place, not the FAST state), so the
   runner waits for `--clear-stop`. That clears the note only, and no reboot is needed.
3. Which plan:
   - the Pi still has the older runner: `rt-01-12.json`, as before;
   - you've copied the new `auto-run.py` and `warm_cache.py` (lane 5 prep): `rt-01-12-fc.json`, the same 12 starts
     asking for the FAST check (the new runner reads it only when asked).

       python3 auto-run-wait.py rt-01-12.json --warm-copy ~/ghb-runs/warm-copies/ws2 --clear-stop --go

4. Watch start 1 for the first 2 minutes if you can: the field minimap should appear and the player should walk.
