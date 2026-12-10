# The night after L6 + I1: batch DG, batch D's G confirmed from the clean seed

One plan, one `--go`, 16 starts, **about 3.5 h**. The plan is `dg-01-16.json`, batch DG in frozen order: 12 controls
and 4 starts of g, with the guest-write wait taken out (2 s instead of 10 s). Every start, both sides, adds
`EDEN_UP_FAULT_LOG=1`. The rules are `sessions/2026-11-22/findings/phase4/BATCH-DG-RULES.md` (sha1 e77a8ba06aab, frozen
2 Dec 01:46 UTC); the plan is sha1 36f759accd7f, and the 16 `runM1DG-*` folders are at the top level and check OK. Route c4fada64155f, as every field batch.

**The one new thing: the cache copy is `cs1`, the clean seed, not `ws2`.** cs1 is ws2 without the driver's caches:
the store, its list, the recipe and the shader set stay; `vulkan_*.bin`, `first_start.list`, `nup/` and all of
`cache/radv` go. The loads will be long, about two and a half minutes of black at the gate.

## Before the night (once, any time before; on the Pi, about 5 minutes)
1. Copy **`make-clean-seed.py`** (this folder) into `runner-31ace18/` on the Pi.
2. On the Pi, in `runner-31ace18/`:

       python3 -I make-clean-seed.py ~/ghb-runs/warm-copies/ws2 ~/ghb-runs/warm-copies/cs1
       python3 -I auto-run-wait.py --check-warm-copy ~/ghb-runs/warm-copies/cs1

   The first command reads ws2 and writes only the new cs1. It refuses if cs1 is already there. It prints 10 files
   kept and 17 dropped. The second must say the copy matches its SHA-256 list.
3. Bring `~/ghb-runs/warm-copies/cs1/SHA256SUMS` and `copy.json` back on the stick, into this folder. Claude checks
   them against ws2's list before the night.

## Before you start (the night itself)
- **L6 + I1's result is off the Pi and copied over** first.
- Nothing else if you haven't played since. If you played: import the field save again from
  `save-exports/field-to-past-field/`.
- The app's menu settings stay the control's (handheld, 1x). The app is closed fully from the home screen.

## On the console and the Pi
1. The alpha stays installed. No reboot unless the console froze since the last night.
2. Copy **`dg-01-16.json`** (this folder) into `runner-31ace18/` on the Pi.
3. On the Pi, **note `cs1`, not `ws2`**:

       python3 auto-run-wait.py dg-01-16.json                                                       # prints, sends nothing
       python3 auto-run-wait.py dg-01-16.json --warm-copy ~/ghb-runs/warm-copies/cs1 --go

4. **After start 1** (about 25 minutes in: the restore, then the start), look at the batch log's `Caches:` line for runM1DG-01-C1. It must read
   **"Total Pipeline Count 0"** and must **not** say "driver pipeline cache loaded". If it says Count 4 or "loaded",
   the copy is wrong: stop between starts (Ctrl-C) and bring the folder over. Nothing that night would count.
5. In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-dg-01-16 folder>`, then copy the folder
   into `automation/batch-dg/` (by stick, as before).

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), or at a hang.
If it stops, don't start again: bring the result over.

**If the night has to end early:** stop it between starts. The rest runs the next night as its own plan, in the
same order.

## After (desk)
    python3 -I automation/batch-dg/after.py PKG automation/batch-dg/<auto-...> ~/Desktop/work/gbb-tools/stk

This runs the copy checks (including every start restored from cs1, not ws2), the import, each start's check (the cs1
boot, both proof lines) and the read (`read-DG.txt`), stopping at the first problem. Then the call, per
BATCH-DG-RULES.md "The calls": repeated, not repeated here, didn't act here, or harm.

## The second sitting (3 Dec: amendments 1 and 2)
The first sitting (`auto-20261203-111334-dg-01-16`) stopped after start 3: the runner's 30 s freeze rule fired during
the clean seed's long load (starts 1 and 2 waited 25 s and 20 s and finished). Starts 1 and 2 are imported and count;
start 3 doesn't and is rerun last. Amendment 1: `sessions/2026-11-22/findings/phase4/BATCH-DG-AMENDMENT-1.md`.

**On the Pi:**
1. Copy `automation/runner-31ace18/auto-run.py` into `runner-31ace18/` (the new `--freeze-wait`; it also has the per-start
   cache copies). The wrapper `auto-run-wait.py` is unchanged.
2. Copy **`dg-04-16-03.json`** (this folder: starts 4-16, then start 3) into `runner-31ace18/`.
3. Before the night, as before: I1's result off the Pi; the field save the newest entry; menu handheld 1x; the app
   closed fully; the stick out.
4. **cs1, and the 90 s freeze limit:**

       python3 auto-run-wait.py dg-04-16-03.json --warm-copy ~/ghb-runs/warm-copies/cs1 --freeze-wait 90                # prints, sends nothing
       python3 auto-run-wait.py dg-04-16-03.json --warm-copy ~/ghb-runs/warm-copies/cs1 --freeze-wait 90 --go

   The print must show `FREEZE RULE: a guest thread waiting 90 s`. After the first start, the `Caches:` line reads
   Total Pipeline Count 0 and no driver pipeline cache loaded, as before.
5. In the morning: state-check, then copy the new result folder into this folder.

**After (desk):** `after.py PKG automation/batch-dg/<the new auto-...> STK` imports the 14 and reads all 16 folders.
Run the sitting check first (`sessions/2026-11-23/findings/sitting_check.py`). The first sitting has only one eligible
control, so it is a weak check, and the read says so.
