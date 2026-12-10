# After DG and I1: batch 9B, every same-store quiet line off together, and TRUST_COPY alone

One plan, one `--go`, 16 starts, **about 3.5 h** (11-13 min a start, restore included). `9b-01-16.json`
(sha1 f4ded40b1fd2) is batch 9B in its order: 8 controls, 4 starts of n and 4 of t. Rules:
`sessions/2026-11-22/findings/phase4/BATCH-9B-RULES.md` (sha1 1a66dcba746a, frozen 3 Dec 17:40 UTC) and its
amendment 1 (sha1 83ce475c70ae: the balanced order, `C n t C C t n C C t n C C n t C`). Route c4fada64155f, the same
bytes as every field batch. The control env is byte-identical to L4P's and L6's.

| arm | taken out |
|---|---|
| n | the 38 same-store lines phase 4 called quiet, all at once (the list is in the rules and in each n folder's header) |
| t | GBB_TRUST_COPY alone |

**A test, not a removal:** nothing here changes the play settings.

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), at a hang, or if
the app is mounted from anywhere but its own folder (`app_elsewhere`). If it stops, don't start again: bring the result
over.

## Before you start
- **DG's and I1's results are off the Pi and copied over** first, and both read.
- If you played since: import the field save again from `save-exports/field-to-past-field/` (the route continues from
  the newest entry).
- The app's menu settings stay the control's (handheld, 1x). The app is closed fully from the home screen.
- The USB stick is out of the console.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. No reboot unless the console froze since the last night.
2. Copy into `runner-31ace18/` on the Pi: **`9b-01-16.json`** (in this folder). If the runner with per-start copies
   isn't on the Pi yet, copy `automation/runner-31ace18/auto-run.py` too; this plan doesn't need it, but it does no
   harm.
3. On the Pi, **`ws2`, not `cs1`** (cs1 was DG's):

       python3 auto-run-wait.py 9b-01-16.json                                                    # prints, sends nothing
       python3 auto-run-wait.py 9b-01-16.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

4. In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-9b-01-16 folder>`, then copy the folder
   into `automation/batch-9b/` (by stick, as before).

**If the night has to end early:** after start 8 there are 4 controls and 2 starts of each arm. Stop it between starts;
the rest (9-16) runs the next night as its own plan, in the same order.

## After (desk)
    python3 -I automation/batch-9b/after.py PKG automation/batch-9b/<auto-...> ~/Desktop/work/gbb-tools/stk

The copy checks, the import, each start's check and the read (`read-9B.txt`), stopping at the first problem, as for
L4P. Then the calls per BATCH-9B-RULES.md: n quiet means the 38 are quiet together and lane 4's five open mix moves
weren't pairs of quiet units; n moved means split by halves in a follow-up batch; t is "no harm seen" at best.
