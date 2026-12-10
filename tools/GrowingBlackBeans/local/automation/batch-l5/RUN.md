# Lane 5: the store builds, then batch L5

Three nights on the console, after batch RT:
- **Night 1, the builds:** planned as one plan, `build-mpr.json`, 9 starts; run as `build-mp.json` (5 Dec) and
  `build-r.json` (6 Dec) for the Pi's room (below). Both stores are proved; p was dropped (amendment 1).
- **Night 1b, the store control (amendment 2, 6 Dec):** `build-s.json`, 3 starts, about 2.5-3.6 h. s is the control
  env on its own store built at the title, as m's and r's were; m and r are called against it.
- **Night 2, the batch:** 32 starts, about 6.9 h.

The draft rules are `sessions/2026-11-22/findings/phase4/BATCH-L5-RULES.draft.md`. They freeze after night 1b,
once all three stores (m, r, s) are proved. Lane 5's list and the three mixes were agreed with Vampinity on D7; two are read (p dropped, amendment 1).

**A test, not a removal:** nothing here changes the play settings.

| mix | arm | lines out | store copy |
|---|---|---|---|
| memory | m | stream ring, scratch keep, transcode keep, sparse page table, lazy present, VMA block 8 | `l5-m` |
| ~~pointers~~ | ~~p~~ | dropped 6 Dec (amendment 1): both proof starts lost the minimap arrow on the field walk | ~~`l5-p`~~ |
| runtime | r | resnapshot, download guards, GR hand, transcode threads, pipeline workers | `l5-r` |
| store control | s | none: the control env, its store built at the title (amendment 2) | `l5-s` |

## Once, on the Pi (a few minutes; any time before night 1)
1. Copy into `runner-31ace18/` on the Pi, over the old ones:
   - `auto-run.py` and `warm_cache.py` from `automation/runner-31ace18/` (`save_copy`, and the FAST check that skips
     set starts; 52 offline tests pass);
   - `make-recipe-seed.py` from this folder.
2. Make the recipe seed, ws2 with only the recipe and the launch note kept. It reads ws2 and never writes over a copy.

       python3 -I make-recipe-seed.py ~/ghb-runs/warm-copies/ws2 ~/ghb-runs/warm-copies/rs1
       python3 auto-run-wait.py --check-warm-copy ~/ghb-runs/warm-copies/rs1

   It should keep 2 files and print each file it dropped. A refusal changes nothing.
3. **Room on the Pi:** the six copies the builds save are about 2 GB each. Check with `df -h ~/ghb-runs` that 15 GB
   or more is free. The runner refuses a copy that won't fit, and the plan then stops with your caches put back.

## Night 1: the builds (`build-mpr.json`)
Per mix, three starts:

| start | boots from | what it does | then saves |
|---|---|---|---|
| set start 1 | `rs1` | the shader pass builds the mix's store from empty at the title, cut at 8,400 s | `l5-<arm>-1` |
| set start 2 | `l5-<arm>-1` | finishes what start 1 left; a few minutes if start 1 finished | `l5-<arm>` |
| proof start | `l5-<arm>` | the field route, as a batch start: the store must be reused | nothing |

A set start never plays: it ends 30 s after the game reaches the title (`set-title.txt`). Its screen stays on the
loading bar for about 2 hours, which is normal. ws2 took 2:12 in one go.

**Before you start** (as for RT):
- RT is done and its folder is copied off. The field save is the newest entry: the proof starts play the field route.
- No console restart since the last good run (or wait about 2 h). The USB stick is out. The menu is unchanged
  (handheld, 1x). The app is closed fully.

On the Pi, in `runner-31ace18/`, copy in `build-mpr.json`, `set-title.txt` and `field-to-past-field.txt`, then:

    python3 auto-run-wait.py build-mpr.json --warm-copy ~/ghb-runs/warm-copies/ws2   # prints, sends nothing (no --go)
    python3 auto-run-wait.py build-mpr.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

The print should list 9 tests, 9 own copies (`rs1`, `l5-m-1`, `l5-m`, ...) and 6 saves.

**The Pi's room decides the split (5 Dec):** each saved copy is ~2.1 GB, and the runner keeps 5 GB free after every
save, so 17 GB free fits four saves, not six. Night 1 is `build-mp.json` (memory and pointers, 6 starts, ~5-7 h). Then,
once `proof.py` says both are PROVED, delete `l5-m-1` and `l5-p-1` on the Pi (6 Dec: m proved, p dropped; `l5-p` is kept on the Pi for the record, never restored in batch L5) and run `build-r.json` (the runtime mix,
~2.5-3.6 h). Delete `shake-1` after the shakedown passes, before night 1.

**Night 1b, `build-s.json` (amendment 2):** written by `python3 -I make-build-plan.py PKG s`: `l5-s-set1` (rs1 ->
`l5-s-1`), `l5-s-set2` (`l5-s-1` -> `l5-s`), `l5-s-proof` (on `l5-s`). Two saves, so the Pi needs about 9.5 GB free
(2 x 2.1 GB and the runner's 5 GB): first delete `l5-r-1` (r is proved); if `df -h ~/ghb-runs` still shows less,
delete `l5-p` too (never restored in L5). Copy `build-s.json` and `set-title.txt` into `runner-31ace18/`, then:

    python3 auto-run-wait.py build-s.json --warm-copy ~/ghb-runs/warm-copies/ws2   # prints, sends nothing (no --go)
    python3 auto-run-wait.py build-s.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

The print should list 3 tests, own copies `rs1`, `l5-s-1`, `l5-s`, and 2 saves. After the console's restart wait
(about 2 h) as always.

**Only one mix tonight?** `python3 -I make-build-plan.py PKG m` writes `build-m.json` (about 2.5-3.6 h). Memory goes
first.

**If it stops**, don't start it again: bring the folder over. A stop after a save keeps every copy saved so far, and
the next plan can start from them.

**After:** run `python3 state-check.py` on the new `auto-...-build-mpr` folder. Copy that folder into
`automation/batch-l5/` by stick. Keep the `l5-*` copies on the Pi. The `l5-<arm>-1` ones can go once the batch has run.

## Desk, between the nights
    python3 -I automation/batch-l5/proof.py PKG automation/batch-l5/<auto-...-build-mpr> ~/Desktop/work/gbb-tools/stk
    python3 -I automation/batch-l5/proof.py PKG automation/batch-l5/<auto-...-build-mpr> ~/Desktop/work/gbb-tools/stk --write

`proof.py` calls an arm PROVED only if all of these hold:
- its last set start says "0 left ... all done";
- the proof start reused a store of its own, with 0 left to prepare and as many pipelines known as the pass stored;
- every env line ran, and none of the arm's lines did.

For s (amendment 2), once night 1b is back; `--add` puts s beside m and r and changes neither:

    python3 -I automation/batch-l5/proof.py PKG automation/batch-l5/<auto-...-build-s> ~/Desktop/work/gbb-tools/stk
    python3 -I automation/batch-l5/proof.py PKG automation/batch-l5/<auto-...-build-s> ~/Desktop/work/gbb-tools/stk --write --add

s's store has ws2's name (no line out), so for s `proof.py` wants that name with counts other than ws2's 3 and 4.

`--write` puts each proved arm's boot into `L5-STORES.json`, beside `batch_kit.py`. A start in that arm then counts only
on exactly that boot. An arm that isn't proved needs an amendment to the draft rules first. Then, on your OK:
1. Freeze the rules: the draft becomes `BATCH-L5-RULES.md`, read-only, and the sha1 goes in its header. Post it on D2.
2. Make and check the folders: `python3 -I sessions/2026-11-22/findings/phase4/batch_kit.py make PKG L5 PKG`.
3. Write the plan: `python3 -I automation/batch-l5/make-plan.py PKG 1 32` writes `l5-01-32.json`. Each arm start
   restores its own store, and the controls restore ws2.

## Night 2: the batch (`l5-01-32.json`)
`C s C m C r C s C r C s C s C m s C r C m C s C m C s C s C r C` (amendment 2: controls, m, r and s all at mean
place 16.5): 16 controls on ws2, 4 each of m and r and 8 of s, each on its own store, about 6.9 h.
The same "before you start" list as night 1 applies. Then:

    python3 auto-run-wait.py l5-01-32.json --warm-copy ~/ghb-runs/warm-copies/ws2   # prints, sends nothing (no --go)
    python3 auto-run-wait.py l5-01-32.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

The print should list 16 own copies (`l5-m` and `l5-r` 4 each, `l5-s` 8) and no saves. The runner stops by itself:
- at a wrong env;
- at a FAST start;
- at a hang;
- at an app mounted from elsewhere.

If it stops, bring the result over.

## After (desk)
    python3 -I automation/batch-l5/after.py PKG automation/batch-l5/<auto-...-l5-01-32> ~/Desktop/work/gbb-tools/stk

As for RT, it runs these in order and stops at the first problem:
- the copy checks: every start restored its own copy, ws2 or its store;
- the import;
- each start's check: the arm's own boot from `L5-STORES.json`;
- the read: seven numbers; s against the batch's eligible controls (13 to 16), m and r against s (6 to 8 s starts).

A moved mix gets a line-by-line split, with rules frozen before its first start. A quiet mix's lines are "quiet in the
mix (L5)" on the numbers; neither mix was looked at for the picture. p's three lines stay untested in L5.
