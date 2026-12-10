# The night after L4S: batch L7W, the JIT set's six lines, each alone

One plan, one `--go`, 36 starts, **about 7 h** (L4B took 11.3 min a start, restore included). `l7w-01-36.json`
(sha1 11432dc81898) is batch L7W in frozen order: 12 controls and 4 starts of each of 6 arms, each arm one JIT line
taken out alone. Rules: `sessions/2026-11-22/findings/phase4/BATCH-L7W-RULES.md` (sha1 01f5e7c8dbf5, frozen
1 Dec 14:10 UTC). Route c4fada64155f, the same bytes as every field batch. The control env is byte-identical to L4S's.

| arm | taken out |
|---|---|
| a | JIT_TABLE (page reuse stops acting with it) |
| b | JIT_FCMP_ADC |
| d | JIT_CHECKBIT_FLAGS |
| e | JIT_FREE_MOVES |
| f | JIT_R13 |
| g | JIT_PAGE_REUSE |

SHADER_REMOVAL_REFRESH isn't here: its action never shows in 101 controls or in play, so it needs no start (the rules say why).

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), or at a hang.
If it stops, don't start again: bring the result over.

## Before you start
- **L4S's result is off the Pi and copied over** first (`automation/batch-l4s/RUN.md`).
- Nothing else, if you haven't played since L4S: the field save is still the newest entry. If you played: import the
  field save again from `save-exports/field-to-past-field/`.
- The app's menu settings stay the control's (handheld, 1x). The app is closed fully from the home screen.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. No reboot unless the console froze since L4S.
2. Copy into `runner-31ace18/` on the Pi: **`l7w-01-36.json`** (new, in this folder). Everything else is unchanged.
3. On the Pi:
       python3 auto-run-wait.py l7w-01-36.json                                                      # prints, sends nothing
       python3 auto-run-wait.py l7w-01-36.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
4. In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-l7w-01-36 folder>`, then copy the folder
   into `automation/batch-l7w/` (by stick, as before).

**If the night has to end early:** after start 18 every arm has 2 starts and there are 6 controls. Stop it between
starts; the rest (19-36) runs the next night as its own plan, in the same order.

## After (desk)
    python3 -I automation/batch-l7w/after.py PKG automation/batch-l7w/<auto-...> ~/Desktop/work/gbb-tools/stk
the copy checks, the import, each start's check and the read (`read-L7W.txt`), stopping at the first problem, as for
L4S. Then the call per BATCH-L7W-RULES.md "The calls" (if a and g both move on fps, a's size includes g's).
