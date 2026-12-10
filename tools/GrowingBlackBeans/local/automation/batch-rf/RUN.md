# Batch RF: waveydude's refusal fit on the alpha (a186-gbb4)

**Not yet: after lane 5's batch and read.** Two nights on the console, both on a186-gbb4, so the build is swapped once.
- **Night A, the store** (`build-rf.json`, 4 starts, ~2.7-3.9 h): a186-gbb4 computes its own store id (`0f221957…`),
  so the alpha's warm store can't load on it. This builds one with lane 5's method (`automation/batch-l5/RUN.md`).
- **Night B, the batch:** both arms on a186-gbb4 and its store, fit off against fit on. Its rules are still to be
  written and frozen, after the store is proved.

The build: `a186-gbb4/README.md`. The fit is waveydude's W-40 (GreenHatBoy PR #44); a186-gbb4 is only its port.

## Before night A
1. **Lane 5 is done:** its batch has run and its folders are copied off. Keep `rs1` on the Pi. The `l5-*` copies
   can go once the L5 read is done (ask first). The store build saves two copies (`rf-1`, `rf`, ~2.1 GB each) and the
   runner keeps 5 GiB free after each: `df -h ~/ghb-runs` should show **10 GB or more** free.
2. **Install a186-gbb4:** close the app; replace the files *inside* the console's `PPSA98515/` with
   `a186-gbb4/PPSA98515/`'s (never rename or replace the folder); reboot; **wait about 2 h** before the first start.
3. The usual list: the field save is the newest entry, the USB stick is out, the menu is unchanged (handheld, 1x),
   the app is closed fully.

## Night A (on the Pi, in `runner-31ace18/`)
Copy in `build-rf.json`, `set-title.txt` and `field-to-past-field.txt` from this folder, then:

    python3 auto-run-wait.py build-rf.json --warm-copy ~/ghb-runs/warm-copies/ws2   # prints, sends nothing
    python3 auto-run-wait.py build-rf.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

The print should list 4 tests, own copies `rs1`, `rf-1`, `rf`, `rf`, and 2 saves (`rf-1`, `rf`).

| start | boots from | what it does | then saves |
|---|---|---|---|
| `rf-set1` | `rs1` | the shader pass builds a186-gbb4's store from empty at the title (cut at 8,400 s) | `rf-1` |
| `rf-set2` | `rf-1` | finishes what set 1 left; minutes if set 1 finished | `rf` |
| `rf-proof-off` | `rf` | the field route, control env: must reuse the store | nothing |
| `rf-proof-on` | `rf` | the field route, control env + `EDEN_UP_PACK_REFUSAL_FIT=1` + `EDEN_UP_PACK_SPARE_BLOCKS=2`: must reuse the same store | nothing |

**If it stops,** don't start it again: bring the folder over. Copy the result into this folder by stick; check
`du -sh` on the Mac before anything is read.

## Desk, after night A

    python3 -I automation/batch-rf/proof-rf.py PKG automation/batch-rf/<auto-...-build-rf> ~/Desktop/work/gbb-tools/stk

PROVED only if: the store is complete ("0 left ... all done"); every start ran 01.219.930 (not the alpha); both
proofs reused the same store with 0 left and as many pipelines known as the pass stored; each ran its env (the fit's
lines absent in one, both present in the other, with `EDEN_UP_PACK_SPARE_BLOCKS target=2 held=2`). Then `--write`
puts the boot into `RF-STORE.json` beside `batch_kit.py`, before the RF rules freeze.

## Still to decide before night B (the rules)
- **The arm:** the fit with 2 spares (waveydude's confirmed v2) as one unit, or the fit alone first.
- **The build-alone check:** the fit-off starts on a186-gbb4 against the alpha's corpus spread, as reported, not gated
  (different store, different build).
- **Size and order:** at least 4 a side; lane 5's 12-against-4 shape is the pattern.
- **What it should move:** refusals and their pack time at the black; the long stalls after it (the seventh number);
  crashes at the load. The rules name them before the first start.

Never pooled with control rows; never shared. Afterwards, put `alpha-T186/PPSA98515` back the same way and reboot.

## The base check (10 Dec 2026, MEASURING.md 1a)
RF's starts all run on a186-gbb4, not the alpha eboot, so the base check fails them unless the build is named. It is
allowed only as a test build (the alpha's source plus the refusal fit's port, off unless set). After the proof, write
`automation/batch-rf/BASE-ALLOW.txt` with one line, `build <version line>`, copied from `rf-proof-off`'s boot trace
(`base_check.py` prints it), and name the same line in RF's frozen rules. The fit's own lines are the arm's, from
each start's `declared.json`. Check the proof starts by hand first:
`python3 -I ~/Desktop/work/gbb-tools/stk/base_check.py <rf-proof-off> --alpha-env alpha-T186/PPSA98515/env.txt --allow-build "<version line>"`.
