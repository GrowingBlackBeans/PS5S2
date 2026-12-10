# L5S: build the m3 and m4 stores (9 Dec 2026, by day)

Plan `build-m3-m4.json` (sha1 912e0623f2b8), made by `make-build-plan.py PKG m3,m4`, the same shape as m1/m2's of 7 Dec.
Six starts, about 9 h (m1/m2: 14:14 → 23:07):

| # | Start | Restores from | Saves as | Script | m1/m2 took |
|---|---|---|---|---|---|
| 1 | l5s-m3-set1 | rs1 (the recipe seed) | l5s-m3-1 | set-title.txt (the prepass) | 2 h 21 |
| 2 | l5s-m3-set2 | l5s-m3-1 | **l5s-m3** | set-title.txt | 1 h 46 |
| 3 | l5s-m3-proof | l5s-m3 | - | field-to-past-field.txt | 8 min |
| 4-6 | the same for m4 | | l5s-m4-1, **l5s-m4** | | |

- **m3** = the control minus `EDEN_NX2_TRANSCODE_KEEP_MIB=32`; **m4** = minus `EDEN_GMMU_SPARSE=1`. Checked against the
  m1/m2 plan: each start's env differs from it by exactly that one line.

## On the Pi

1. **Room.** The build saves four copies, about 1.8-2.0 GB each (~7.6 GB), and the runner keeps 5 GiB free: **13 GB free
   is needed.**

       df -h ~/ghb-runs
       ls ~/ghb-runs/warm-copies/

2. **Clear the two pass-1 copies** (only intermediate steps; the finished `l5s-m1` and `l5s-m2` they made are kept, and
   either can be rebuilt from rs1 if ever needed):

       rm -rf ~/ghb-runs/warm-copies/l5s-m1-1 ~/ghb-runs/warm-copies/l5s-m2-1
       df -h ~/ghb-runs

   Still under 13 GB? Then also `l5s-m1` and `l5s-m2` (sitting 1 is read; nothing restores them again).
   Never delete `ws2`, `rs1` or `l5-s`.

3. **Copy in** `build-m3-m4.json`, `set-title.txt` and `field-to-past-field.txt` (from `automation/batch-l5s/`) to
   `runner-31ace18/`, then print the plan (sends nothing), and run it:

       python3 auto-run-wait.py build-m3-m4.json --warm-copy ~/ghb-runs/warm-copies/ws2
       python3 auto-run-wait.py build-m3-m4.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

   The print should list the copies rs1, l5s-m3-1, l5s-m3, l5s-m4-1, l5s-m4 and the saves l5s-m3-1, l5s-m3, l5s-m4-1,
   l5s-m4. Handheld (the console's video setting stays handheld; 9CF's docked sitting is Mon 14).

4. **Watch the first start** for a minute: the boot reads `store prep_... new (0 pipelines)`, Total Pipeline Count 0,
   and the prepass starts. A runner note `script_stopped` here is a stop, read it before anything else.

## After (desk)

Copy the `auto-...-build-m3-m4` folder into `automation/batch-l5s/`, then:

    python3 -I automation/batch-l5s/proof.py PKG automation/batch-l5s/<auto-...-build-m3-m4> ~/Desktop/work/gbb-tools/stk
    python3 -I automation/batch-l5s/proof.py ... --write       # adds m3, m4 to phase4/L5S-STORES.json
    python3 -I automation/batch-l5s/freeze.py PKG L5S2         # checks; then --go on the user's OK

Rule: if a single isn't proved, its sitting runs the other single alone. Sitting 2 (`l5s2-01-NN.json`) by night.

## The gap: m5's store alone (9 Dec, ~15:15 → ~19:45, before sitting 2)

Agreed 9 Dec: the 15:00-21:00 gap builds **m5's store only** (`build-m5.json`, sha1 655d22e91e1c, made by
`make-build-plan.py PKG m5`; byte-identical to the first three starts of `build-m5-m6.json`, and each start differs from
m3's by exactly the single's line). Three starts, about 4 h 25 (m1 alone: 14:15 → 18:39). It ends about 19:45, 1¼ h
before sitting 2.

**This departs from the rules' pair order** ("Before the next pair's builds: that sitting read…", which is there for the
Pi's room). No sitting's numbers change; the room is checked below instead. Noted in EVALUATION/DELTAS.md.

**Go only if all three hold**, else leave the console idle until sitting 2:
1. the m3/m4 build is back **by 16:00**;
2. `proof.py` (the read, no `--write` needed yet) proves **both** m3 and m4;
3. the Pi has room (step 1 below).

On the Pi:

1. **Room.** m3/m4 are proved, so their pass-1 copies are done with; `l5s-m1`/`l5s-m2` too if still there:

       rm -rf ~/ghb-runs/warm-copies/l5s-m3-1 ~/ghb-runs/warm-copies/l5s-m4-1
       rm -rf ~/ghb-runs/warm-copies/l5s-m1 ~/ghb-runs/warm-copies/l5s-m2
       df -h ~/ghb-runs

   Two new copies (~4.2 GB) plus the runner's 5 GiB (5.4 GB): **10 GB free is needed.** Never delete `ws2`, `rs1`, `l5-s`,
   `l5s-m3` or `l5s-m4` (sitting 2 restores the last two).

2. **Copy in** `build-m5.json` to `runner-31ace18/` (the two scripts are already there, unchanged), print, then run:

       python3 auto-run-wait.py build-m5.json --warm-copy ~/ghb-runs/warm-copies/ws2
       python3 auto-run-wait.py build-m5.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

   The print lists the copies rs1, l5s-m5-1, l5s-m5 and the saves l5s-m5-1, l5s-m5. Handheld.

3. **Watch the first boot** as for m3 (`new (0 pipelines)`, the prepass starts).

4. **By 20:45 at the latest**: if the build is still running, Ctrl-C it (the runner never cuts a save off halfway: it
   waits for the save, then puts `env.txt` back; GUIDE.md) and start sitting 2 at 21:00 anyway. An unfinished m5 is
   rebuilt by day tomorrow with m6. Sitting 2 must start on time.

At the desk, **before** sitting 2 is frozen: copy the `auto-...-build-m5` folder in, `proof.py ... ` then `--write` (adds
m5 to L5S-STORES.json; additive, it changes none). Tonight's order and the three-single sitting: `RUN-tonight-9dec.md`. **Thu 10 by day then builds m6 and r1** (`build-m6-r1.json`, sha1
ca6ad217aa3b, made by `make-build-plan.py PKG m6,r1`: its starts are byte-identical to m6's in `build-m5-m6.json` and
r1's in `build-r1-r2.json`), not `build-m5-m6.json`, so m5 isn't built twice. Before it: sitting 2 read and copied off,
then `l5s-m3`, `l5s-m4` and `l5s-m5-1` deleted, and 13 GB free (four new copies; `l5s-m5` stays for sitting 3).
**If m5 didn't build today**, Thursday runs `build-m5-m6.json` as planned and the one-ahead schedule starts a day later.
