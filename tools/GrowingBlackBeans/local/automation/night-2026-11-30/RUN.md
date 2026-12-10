# Next night: batch L4B, lane 4's second mix

One plan, one `--go`, 44 starts, **about 8.5 h** (L4 took 11.6 min a start, restore included). `l4b-01-44.json`
(sha1 d9a105c9e858) is batch L4B in frozen order: 12 controls and 4 starts of each of 8 arms (rules
`sessions/2026-11-22/findings/phase4/BATCH-L4B-RULES.md`, sha1 5c3bd38d129e, frozen 30 Nov 10:34 UTC). Route
c4fada64155f, the same bytes as every field batch. The control env is byte-identical to L4's controls.

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), or at a hang.
If it stops, don't start again: bring the result over. Arm h (dynamic fps out) is the one to watch: if it hangs, the
hang is h's result and the rest is planned from the next number.

## After a play session (30 Nov: runPlay6 first, then L4B, no reboot)
Play doesn't touch what L4B reads, as long as these four hold:
- **The field save is the newest entry.** The runner doesn't restore saves: every start continues from the newest
  one. After play, import the field save again from `save-exports/field-to-past-field/` (check the script there
  against `field-to-past-field.txt` here: sha1 c4fada64155f).
- **The app's menu settings are the control's** (handheld, 1x, as last night). The runner keeps the menu file as
  it finds it. The import compares this batch's `config-before.json` with L4's.
- **The app is closed fully** from the home screen.
- **Play logs first**, if you want them: the first start overwrites `user/log/eden_log.txt`.

No cache or store refresh is needed, and none is used: the runner sets your caches aside, restores the ws2 copy
whole before every start, and puts your caches back at the end. env.txt is the same: each start gets its own, and
yours goes back at the end.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. A reboot isn't needed unless the folder was swapped or the
   console froze since the last night.
2. Copy into `runner-31ace18/` on the Pi: **`l4b-01-44.json`** (new). The other files are unchanged from the last
   two nights (`auto-run.py` 82b256af7356, `eglog.py`, `state-check.py`, `field-to-past-field.txt`); copy them again
   only if in doubt.
3. On the Pi:
       python3 auto-run-wait.py l4b-01-44.json                                                      # prints, sends nothing
       python3 auto-run-wait.py l4b-01-44.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
   (`--new-boot` / `--clear-stop` only if the runner refuses because of an earlier stop.)
4. When it ends: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-l4b-01-44 folder>`, then copy the folder
   to the stick, let the copy finish, eject.

**If the night has to end early:** after start 22 every arm has 2 starts and there are 6 controls. Stop it between
starts; the rest (23-44) runs the next night as its own plan, in the same order.

## After (desk)
1. The copy: `du -sh`, no 0-byte files, every note, 44 restores and 44 warm boots (or up to the stop). Then
   `diff` its `config-before.json` against `automation/batch-l4/auto-20261129-200720-l4-01-40/config-before.json`:
   any difference is a menu setting changed since L4, and it stops the read until it's understood.
2. `python3 -I automation/batch-l4b/import-run.py PKG <result>`, `batch_kit.py start PKG L4B PKG n <stk>` for each,
   `state-check.py`, then `read` (10 eligible controls needed).
3. Then the two-mix call for each of the 23 units (L4 + L4B), and the singles for units that moved in both.
