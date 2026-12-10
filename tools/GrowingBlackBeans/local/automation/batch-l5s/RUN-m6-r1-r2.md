# L5S: build m6, r1, r2 (Thu 10 Dec, 07:00 → ~20:20), then sitting 3 (~20:45 → ~03:45)

> **Not used (10 Dec, 07:10):** the Pi has 16 GB free, room for two stores only. See `RUN-m6-r1.md`.

Under **amendment 2** (draft `sessions/2026-11-22/findings/phase4/BATCH-L5S-AMENDMENT-2.draft.md`): sitting 3 is m6, r1,
r2 in sitting 2's 36-start order; sitting 4 (Fri) is r3, r4, r5. The amendment is frozen only at tonight's freeze, on
your OK. The build itself doesn't depend on it: the first six tests are `build-m6-r1.json`'s, byte for byte.

Plan `build-m6-r1-r2.json` (sha1 4fb69536c7c6), made by `make-build-plan.py PKG m6,r1,r2`. Nine starts: per store,
set start 1 from rs1 (2 h 21), set start 2 (1 h 46), proof on the field route (8 min). About 13 h 20 with restores.
Each env is the control minus its one line (m6 `EDEN_VMA_BLOCK_MIB`, r1 `EDEN_NX2_RESNAPSHOT`, r2
`EDEN_NX2_DOWNLOAD_GUARDS`), checked against m5's build.

## On the Pi, at 07:00 (after play)

1. **Room.** Six new copies (~2.0 GiB each) plus the runner's 5 GiB: **18 GB free is needed.**

       df -h ~/ghb-runs
       ls ~/ghb-runs/warm-copies/

   Delete sitting 2's copies (read; nothing restores them again; your drive holds a copy):

       rm -rf ~/ghb-runs/warm-copies/l5s-m3 ~/ghb-runs/warm-copies/l5s-m4 ~/ghb-runs/warm-copies/l5s-m5 ~/ghb-runs/warm-copies/l5s-m5-1

   Also `l5s-m1`, `l5s-m2` and any other `*-1` if still there. **Never delete `ws2`, `rs1` or `l5-s`**, or the runner.
   Send the `ls` output to the desk first if anything else is there.

2. **Copy in** `build-m6-r1-r2.json`, `set-title.txt`, `field-to-past-field.txt` (this folder) to `runner-31ace18/`,
   print, then go:

       python3 auto-run-wait.py build-m6-r1-r2.json --warm-copy ~/ghb-runs/warm-copies/ws2
       python3 auto-run-wait.py build-m6-r1-r2.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

   The print lists the copies rs1, l5s-m6-1, l5s-m6, l5s-r1-1, l5s-r1, l5s-r2-1, l5s-r2 and six saves. Handheld.

3. **Watch the first start** for a minute: `store prep_... new (0 pipelines)`, Total Pipeline Count 0, the prepass
   starts. A runner note `script_stopped` is a stop: read it first.

## Evening (desk, then Pi)

| when | step | who |
|---|---|---|
| ~20:20 | build back: copy `auto-...-build-m6-r1-r2` into this folder, `du -sh` on the Mac | you |
| at once | `proof.py PKG <it> STK`, then `--write` (m6, r1, r2 into L5S-STORES.json) | desk |
| ~20:35 | `freeze.py PKG L5S3 --amendment 2` (checks), then `--go` on your OK: writes amendment 2, 36 folders, `l5s3-01-36.json` | desk |
| ~20:45 | the plan and `field-to-past-field.txt` to the Pi, print, `--go` | you |
| ~03:45 | sitting 3 ends (sitting 2: 419 min); console free by 05:00 | |

Print and go for the sitting:

    python3 auto-run-wait.py l5s3-01-36.json --warm-copy ~/ghb-runs/warm-copies/ws2
    python3 auto-run-wait.py l5s3-01-36.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

The print lists ws2, l5-s, l5s-m6, l5s-r1, l5s-r2. **Latest start for the sitting: 21:45** (7 h + margin before 05:00).
After that, stop between starts at the end of a half, or move the sitting a night.

**A store not proved:** the sitting runs the other two in the rules' 32-start pair order (`freeze.py PKG L5S3` without
the flag can't do this under amendment 2; ask the desk), and the third goes to Friday.

Friday repeats this with `build-r3-r4-r5.json` (made Friday morning once sitting 3 is read, so its copies can go).
