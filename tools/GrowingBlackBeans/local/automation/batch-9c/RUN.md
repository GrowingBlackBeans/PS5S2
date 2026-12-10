# Batch 9C (9c step 2): the 25 memory lines quiet handheld, off together, DOCKED

Two plans, 16 starts in one sitting, **about 3.5-4 h** (D0: 95 min for 8). `9c-01.json` (sha1 c8545fc24348) is start 1
alone; `9c-02-16.json` (sha1 bc125200fb26) is the rest, in order. Order `C q q C q C C q q C C q C q q C`: 8 docked
controls, 8 of q. Rules: `sessions/2026-11-22/findings/phase4/BATCH-9C-RULES.md` (sha1 36b382875b32, frozen 8 Dec 18:24
UTC; Q there is q here). Route c4fada64155f. The control env is byte-identical to D0's and L5's controls.

| arm | taken out |
|---|---|
| q | the 25 memory lines phase 4 called quiet handheld, all at once (the list is in the rules and every q folder's header) |

**A test, not a removal:** nothing here changes the play settings.

The runner stops by itself at a wrong env, the first FAST start, a hang, or the app mounted from elsewhere. **It does not
check docked**: that's why start 1 runs alone first.

## When
By day, console-free, not on a night of L5S and not on a day a store pair is built. After a console restart, wait ~2 h.

## Before you start
- The last L5S sitting's result is off the Pi and copied over.
- If you played since: import the field save again from `save-exports/field-to-past-field/`.
- **Set the app's menu to docked, 1x** (OoT's console mode). The app is closed fully from the home screen.
- The USB stick is out of the console.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder.
2. Copy `9c-01.json` and `9c-02-16.json` (this folder) into `runner-31ace18/` on the Pi.
3. **Start 1 alone,** on ws2:

       python3 auto-run-wait.py 9c-01.json                                                       # prints, sends nothing
       python3 auto-run-wait.py 9c-01.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

4. **Check it docked** on the Pi before going on: in the new `auto-...-9c-01` folder,

       grep -c "Console mode: Docked" run*-runM19C-01-C1/stderr.log                               # must print 1

   If it prints 0: stop. Set the menu, and run `9c-01.json` again (the void start doesn't count).
5. Then the rest:

       python3 auto-run-wait.py 9c-02-16.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

6. **Right after: set the menu back to handheld, 1x**, before the next L5S sitting (its check compares the menu and stops).
7. Copy both `auto-...` folders into `automation/batch-9c/` (by stick).

**If the sitting has to end early:** after start 8 there are 4 controls and 4 of q. Stop between starts; 9-16 run another
day as their own plan, in the same order (`make-plan.py PKG 9 16`), docked again.

## After (desk)
    python3 -I automation/batch-l5/after.py PKG automation/batch-9c/<auto-...-9c-01> ~/Desktop/work/gbb-tools/stk --batch 9C --check-only
    python3 -I automation/batch-l5/after.py PKG automation/batch-9c/<auto-...-9c-02-16> ~/Desktop/work/gbb-tools/stk --batch 9C

The copy checks (the menu against D0's docked menu file), the import (`import-run.py`: refuses a folder not declared
docked or a start that didn't boot docked), each start's check (docked boot, all 25 echoed in a control and none in q, the
gate line in controls only) and the read (`read-9C.txt`). Then the calls per BATCH-9C-RULES.md: a crash in q with no
control crash, or p < 0.01 on any of the seven, is moved and splits 9c by family; quiet calls each of the 25 quiet docked.
Reported per start beside it: the census at the black and `eglog/poolwalk.py` at the first walk after the black.
