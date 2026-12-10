# Batch 9CF: 9C split by memory family, DOCKED

Two plans, 36 starts in one sitting, **about 7 h** (9C: 175 min for 15). `9cf-01.json` (sha1 2cf649e92bf1) is start 1
alone; `9cf-02-36.json` (sha1 c418384f11f9) is the rest, in order:

`j h C v e C p t C t p C e v C h j C | C j h C v e C p t C t p C e v C h j`

12 docked controls, 4 of each arm. Rules: `sessions/2026-11-22/findings/phase4/BATCH-9CF-RULES.md` (sha1 ea090ce78f2d,
frozen 9 Dec 01:14 UTC). Route c4fada64155f. The control env is byte-identical to 9C's, D0's and L5's controls.

| arm | family taken out (each line unset) |
|---|---|
| h | load and heap holds (5 lines) |
| v | reserves (3) |
| e | heap (2) |
| p | pipelines (9) |
| t | texture cache (3) |
| j | JIT and kernel (3): page reuse, JIT cache sizes, kernel resource cap |

**A test, not a removal:** nothing here changes the play settings.

The runner stops by itself at a wrong env, the first FAST start, a hang, or the app mounted from elsewhere. **It does not
check docked**: that's why start 1 runs alone first. Start 1 is an arm start (j); that's the order, not a mistake.

## When
Mon 14 by the schedule's "9C moved" branch: one night, not on a night of L5S and not on a day a store pair is built.
After a console restart, wait ~2 h.

## Before you start
- The last L5S sitting's result is off the Pi and copied over.
- If you played since: import the field save again from `save-exports/field-to-past-field/`.
- **Set the app's menu to docked, 1x.** The app is closed fully from the home screen.
- The USB stick is out of the console.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder.
2. Copy `9cf-01.json` and `9cf-02-36.json` (this folder) into `runner-31ace18/` on the Pi.
3. **Start 1 alone,** on ws2:

       python3 auto-run-wait.py 9cf-01.json                                                      # prints, sends nothing
       python3 auto-run-wait.py 9cf-01.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

4. **Check it docked** on the Pi before going on: in the new `auto-...-9cf-01` folder,

       grep -c "Console mode: Docked" run*-runM19CF-01-J1/stderr.log                             # must print 1

   If it prints 0: stop. Set the menu, and run `9cf-01.json` again (the void start doesn't count).
5. Then the rest:

       python3 auto-run-wait.py 9cf-02-36.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

6. **Right after: set the menu back to handheld, 1x.**
7. Copy both `auto-...` folders into `automation/batch-9cf/` (by stick).

**If the sitting has to end early:** after start 18 every arm has 2 starts and there are 6 controls. Stop between
starts; 19-36 run another night as their own plan, in the same order (`make-plan.py PKG 19 36`), docked again.

## After (desk)
    python3 -I automation/batch-l5/after.py PKG automation/batch-9cf/<auto-...-9cf-01> ~/Desktop/work/gbb-tools/stk --batch 9CF --check-only
    python3 -I automation/batch-l5/after.py PKG automation/batch-9cf/<auto-...-9cf-02-36> ~/Desktop/work/gbb-tools/stk --batch 9CF

The copy check (the menu against D0's docked menu file), the import (`import-run.py`: refuses a folder not declared
docked or a start that didn't boot docked), each start's check (docked boot; each family's lines echoed everywhere but
its own arm; the gate line absent only in p; the page-reuse counter and the cache-size line absent only in j) and the
read (`read-9CF.txt`). Then the calls per BATCH-9CF-RULES.md, and beside them the desk read's check, guest CPU per frame
on the walk by arm and by worker pool, with each start's walk length (`walk_s`):

    python3 -I ~/Desktop/work/gbb-tools/eglog/guestcpu.py PKG 'runM19CF-*'

(eglog's port of the 9C read's script, 9 Dec: the same numbers on 9C's 16 starts, plus walk_s; tested.)
