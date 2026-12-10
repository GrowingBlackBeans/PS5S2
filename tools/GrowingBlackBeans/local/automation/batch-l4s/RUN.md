# Tonight (30 Nov into 1 Dec): batch L4S, lane 4's singles

One plan, one `--go`, 44 starts, **about 8.5 h** (L4B took 11.3 min a start, restore included). `l4s-01-44.json`
(sha1 069c34b44a61) is batch L4S in frozen order: 12 controls and 4 starts of each of 8 arms, each arm one unit
taken out alone. Rules: `sessions/2026-11-22/findings/phase4/BATCH-L4S-RULES.md` (sha1 ba9379ddc3a7, frozen
1 Dec 02:40 UTC). Route c4fada64155f, the same bytes as every field batch. The control env is byte-identical to
L4B's controls.

| arm | taken out |
|---|---|
| a | thread placement (PS5_PIN, PS5_PLACE) |
| b | UP_OOT_POLL_BACKOFF |
| d | JIT_DISPATCH_BITS |
| e | UP_TC_SHORT_COLLECT |
| f | UP_TC_OOM_SPARE_FRAMES |
| g | MESA_SHADER_CACHE_MAX_SIZE |
| j | RADV_PS5_DISK_CACHE_PUT_NEW |
| k | UP_STALE_TARGETS |

The runner stops by itself at a wrong env (`env_not_taken`), at the first FAST start (`fast_state`), or at a hang.
If it stops, don't start again: bring the result over.

## Before you start
- **Nothing to do if you haven't played since L4B.** The starts discard their saves, so the field save is still the
  newest entry. If you played since: import the field save again from `save-exports/field-to-past-field/` (check
  the script there against `field-to-past-field.txt` here: sha1 c4fada64155f).
- **The app's menu settings stay the control's** (handheld, 1x). The import compares `config-before.json` with L4's.
- **The app is closed fully** from the home screen.

## On the console and the Pi
1. The alpha stays installed; don't swap the app folder. No reboot needed unless the console froze since L4B.
2. Copy into `runner-31ace18/` on the Pi: **`l4s-01-44.json`** (new, in this folder). Everything else is unchanged
   from L4B (`auto-run.py` 82b256af7356, `eglog.py`, `state-check.py`, `field-to-past-field.txt`).
3. On the Pi:
       python3 auto-run-wait.py l4s-01-44.json                                                      # prints, sends nothing
       python3 auto-run-wait.py l4s-01-44.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go
   (`--new-boot` / `--clear-stop` only if the runner refuses because of an earlier stop.)
4. In the morning: `python3 state-check.py ~/ghb-runs/logs/<the new auto-...-l4s-01-44 folder>`, then copy the
   folder into `automation/batch-l4s/` (by stick, as before).

**If the night has to end early:** after start 22 every arm has 2 starts and there are 6 controls. Stop it between
starts; the rest (23-44) runs the next night as its own plan, in the same order.

## After (desk)
1. The copy: `du -sh`, no 0-byte files, every note, 44 restores and 44 warm boots (or up to the stop). `diff` its
   `config-before.json` against L4's (`automation/batch-l4/auto-20261129-200720-l4-01-40/config-before.json`).
2. `python3 -I automation/batch-l4s/import-run.py PKG <result>`, `batch_kit.py start PKG L4S PKG n <stk>` for
   each, `state-check.py`, then `read PKG L4S PKG <stk>` (10 eligible controls needed). k's proof:
   `EDEN_UP_STALE_TARGETS: N stale render targets deleted` absent in k, present in every other start.
3. The singles call per unit (BATCH-L4S-RULES.md "The calls"), then credit each mix's moves.

## After, in three commands (added 1 Dec; each tested on L4B's filed runs)
    python3 -I automation/batch-l4s/after.py PKG automation/batch-l4s/<auto-...> ~/Desktop/work/gbb-tools/stk
does steps 1-2 above and stops at the first problem: a missing or empty file, a start without its restore, a FAST
start, the menu file not L4's, a start that isn't warm, isn't as written or didn't complete. It prints every runner
note and stops until you add `--notes-read`; after a decision on starts that don't count, `--read-anyway`. The read
is saved as `automation/batch-l4s/read-L4S.txt`.
    python3 -I automation/batch-l4s/singles.py PKG ~/Desktop/work/gbb-tools/stk
step 3: each unit alone, its size, and each mix group's moves credited to the units that carry them (or
"unexplained", naming the partners never run alone, such as SHADER_REMOVAL_REFRESH). `--test` checks the rule.
    python3 -I automation/repack_l4s.py <GHB clone with tools/> <stage dir> <date of start 1>
packs all 44 with their notes (restore line, VMA dumps, numbers; a control cut at the close says it counts). Audit after.
The floor note in the rules (0.0011) is wrong: it's 1/1820, about 0.0005 (PR #54). The read says so; the calls don't change.
