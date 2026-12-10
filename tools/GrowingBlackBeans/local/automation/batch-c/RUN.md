# Batch C on the runner (25 Nov 2026: frozen, pushed, folders and plan made)

**Done 25 Nov:** batch B read (#48); rules frozen 18:21 UTC (sha1 4d083ca2d204) and pushed with waits.py
(`growingblackbeans/batch-c-rules`, 7772578); D2 claim posted (discussioncomment-19897939); 28 folders + the probe at
PKG's top level, kit check OK; `c-01-28.json` (29 tests) and `field-to-past-field.txt` written here. **Next: the console.**

Taken over from Vampinity on 25 Nov ("Yes please, take C… D only if C's waits probe shows active waits"). Arms: w table
reserve, x scratch release at an area change, y keep arenas, z memory report thread; 12 controls; then start 29, the
waits probe (control + `EDEN_UP_FAULT_LOG=1`). 29 starts, about 6 h 15 min on the runner.
Rules: `sessions/2026-11-22/findings/phase4/BATCH-C-RULES.md` (DRAFT).

## Before (desk; going public only on the user's OK)
1. Batch B read (its result is needed first; recopy pending, 25 Nov).
2. Freeze the rules: replace the DRAFT line with the UTC time, push them, and post a D2 claim line saying we run C.
3. The folders and the probe at PKG's top level:
       python3 -I sessions/2026-11-22/findings/phase4/batch_kit.py make PKG C PKG
       python3 -I automation/batch-c/make-probe.py PKG PKG
4. The plan, all 29 in one run (the probe is added after start 28):
       python3 -I automation/batch-c/make-plan.py PKG 1 28        # writes c-01-28.json (29 tests) + the route
   Dry run 25 Nov in the scratchpad: 28 folders OK, each arm drops only its own line, the probe adds only the fault log.

## On the console (the user)
The alpha installed (not a186-gbb3), the field save the newest entry. On the Pi, from `runner-31ace18/`:
    python3 auto-run-wait.py c-01-28.json                                               # prints the plan, sends nothing
    python3 auto-run-wait.py c-01-28.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
**`--warm-copy` every time.** When it's done, copy the whole result folder from `~/ghb-runs/logs/`, wait for the copy to
finish, eject the stick, and check on the Mac that the files aren't 0 bytes (`du -sh` on the folder: a full batch is
hundreds of MB). Batch B's first copy came back empty.

## After
1. Every start checked for the restore (`warm.log`, `warm-note.json`) before the import.
2. `python3 -I automation/batch-c/import-run.py PKG <result folder>` (the probe imports with them).
3. `batch_kit.py start PKG C PKG <n> <stk>` for starts 1-28, then `batch_kit.py read PKG C PKG <stk>`.
4. `python3 -I automation/batch-c/waits.py PKG`: which waits are active, so whether batch D runs and with which arms.
