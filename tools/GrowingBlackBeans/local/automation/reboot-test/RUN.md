# The reboot test, before CR (27 Nov 2026)

**Question:** does a fresh reboot put the game in the FAST state? That's the state 14 of the L7 redo's 22 starts ran
in: half the field's work, ~28 fps, 7 gate misses. It showed up in 0 of the 87 runner starts before tonight, and the
redo was the first batch run straight after a reboot. Findings: `automation/batch-l7/REDO-SPLIT-FINDING.md`.

**The test:** 3 control starts (CR's control env, line for line; the field route), straight after a reboot. About 35 min.

**Decision rule** (written before the test):
- **Any start FAST:** the reboot reproduces it. CR doesn't run tonight, and the "reboot before every batch" rule gets
  looked at again. (What the game drew differently needs a picture: no PS5 recording is possible, so that's a
  separate question.)
- **All 3 normal:** the reboot alone doesn't reproduce it. CR runs right after, on the same reboot, and its result
  gets the same check before anything is imported. The cause stays open.

## On the console and the Pi
Copy this folder (`rb-01-03.json`, `field-to-past-field.txt`, `state-check.py`, `eglog.py`) into `runner-31ace18/` on the Pi.

1. The alpha is in the app folder (it is, since the redo). Reboot the PS5 and load ftpsrv and websrv as usual.
2. ~~A PS5 recording~~: not possible (27 Nov: the PS5 won't record the app). The test runs on the logs alone; nothing
   is added to the env to get a picture, so it stays CR's control env.
3. On the Pi:
       python3 auto-run-wait.py rb-01-03.json                                                     # prints, sends nothing
       python3 auto-run-wait.py rb-01-03.json --warm-copy ~/ghb-runs/warm-copies/ws2 --new-boot --go
4. When it ends, on the Pi:
       python3 state-check.py ~/ghb-runs/logs/<the new auto-...-rb-01-03 folder>
   The last line says how many were FAST.
5. **0 FAST:** run CR straight away, without another reboot (`batch-cr/RUN.md`; drop `--new-boot` unless the runner
   asks for it). **Any FAST:** stop there. Copy the result folder to the stick and bring it over.
