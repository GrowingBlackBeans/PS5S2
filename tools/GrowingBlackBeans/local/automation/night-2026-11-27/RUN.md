# Tonight, 27 Nov 2026: L7's 14 FAST starts

One plan, one `--go`, 14 starts, about 2.8 h. `night-l7-14.json` (sha1 d6a6cf4d4e91) is `l7-01-28.json`'s own entries
7-13 and 15-21 (the redo's FAST starts), unchanged, in frozen order. Route c4fada64155f.
(CR's three control reruns are dropped: a cut at the close counts now, `sessions/2026-11-27/findings/CLOSE-CUTS.md`.
The plan with them is kept as `night-cr3-l7-14.superseded.json`; don't run it.)

**New tonight:** the runner stops by itself at the first start in the FAST state (ending `fast_state`; same rule as
`state-check.py`), so a FAST night costs one start, not two hours. It needs `eglog.py` beside `auto-run.py`: without
it, the first start refuses before anything moves. A cut at the close no longer costs a control.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. A reboot isn't needed unless the folder was swapped or the
   console froze (the runner's env stop catches a wrong env either way).
2. Copy into `runner-31ace18/` on the Pi: `auto-run.py` (replaces the one there), `eglog.py`, `state-check.py`,
   `night-l7-14.json`, `field-to-past-field.txt`.
3. On the Pi:
       python3 auto-run-wait.py night-l7-14.json                                                      # prints, sends nothing
       python3 auto-run-wait.py night-l7-14.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
   (`--new-boot` only if the runner refuses because of an earlier stop and the console was rebooted since; it reboots
   nothing, it only clears the runner's own note of that stop. `--clear-stop` does the same without a reboot.)
4. When it ends: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-night-l7-14 folder>`, then copy the folder
   to the stick. **If it stopped with "THE GAME RAN IN THE FAST STATE"**: don't start again; bring it over.

## After (desk)
1. The copy: `du -sh`, no 0-byte files, every note, 14 restores and 14 warm boots (or up to the stop).
2. `python3 -I automation/batch-l7/import-run.py PKG <result>`, `batch_kit.py start` for 7-13 and 15-21, then `read`
   (10 eligible controls needed; 6 now, 6 more tonight).
