# Tonight, 29 Nov 2026: batch L4, lane 4's first mix

One plan, one `--go`, 40 starts, **about 7.8 h** (11.6 min a start last night, restore included). `l4-01-40.json`
(sha1 f90e2c3ccbfa) is batch L4 in frozen order: 12 controls and 4 starts of each of 7 arms (rules
`sessions/2026-11-22/findings/phase4/BATCH-L4-RULES.md`, sha1 933454efc152, frozen 29 Nov 22:16 UTC). Route c4fada64155f,
the same bytes as every field batch. The control env is byte-identical to last night's L7 controls.

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), or at a hang.
If it stops, don't start again: bring the result over.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. A reboot isn't needed unless the folder was swapped or the
   console froze since last night.
2. Copy into `runner-31ace18/` on the Pi: **`l4-01-40.json`** (new). The other files are already there from last night
   and unchanged (`auto-run.py` 82b256af7356, `eglog.py`, `state-check.py`, `field-to-past-field.txt`); copy them again
   only if in doubt.
3. On the Pi:
       python3 auto-run-wait.py l4-01-40.json                                                      # prints, sends nothing
       python3 auto-run-wait.py l4-01-40.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
   (`--new-boot` / `--clear-stop` only if the runner refuses because of an earlier stop.)
4. When it ends: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-l4-01-40 folder>`, then copy the folder to
   the stick, let the copy finish, eject.

**If the night has to end early:** after start 20 every arm has 2 starts and there are 6 controls. Stop it between
starts; the rest (21-40) runs the next night as its own plan, in the same order.

## After (desk)
1. The copy: `du -sh`, no 0-byte files, every note, 40 restores and 40 warm boots (or up to the stop).
2. `python3 -I automation/batch-l4/import-run.py PKG <result>`, `batch_kit.py start PKG L4 PKG n` for each, then
   `read` (10 eligible controls needed).
3. Then the second mix: every unit with new partners, frozen before its first start.
