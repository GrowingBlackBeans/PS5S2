# L5S: build m6 and r1 (Thu 10 Dec, ~07:15 → ~16:05), then sitting 3 as frozen

The Pi has 16 GB free after the deletions. A pair needs about 14 GB (four copies of ~2.0 GiB, plus the runner's 5 GiB),
so it fits. Three stores would need about 18 GB, so we stay with pairs. Sitting 3 is m6 + r1 under **amendment 1 as
frozen** (the rules' 32-start pair order). Amendment 2 is not needed and stays a draft
(`RUN-m6-r1-r2.md` and `build-m6-r1-r2.json` are not used).

Plan `build-m6-r1.json` (sha1 ca6ad217aa3b; its six tests are identical to the first six of the three-store plan).
Each store: set start 1 from rs1 (2 h 21), set start 2 (1 h 46), a proof start on the field route (8 min). About 8 h 50
in all (m3/m4 took 531 min). m6 = the control minus `EDEN_VMA_BLOCK_MIB`; r1 = minus `EDEN_NX2_RESNAPSHOT`.

## On the Pi, now

1. **Room:** `df -h ~/ghb-runs` shows 14 GB or more free; `ls ~/ghb-runs/warm-copies/` still holds `ws2`, `rs1`, `l5-s`.
2. **Copy in** `build-m6-r1.json`, `set-title.txt` (b05720192b6d) and `field-to-past-field.txt` (c4fada64155f) from
   this folder to `runner-31ace18/`, then:

       python3 auto-run-wait.py build-m6-r1.json --warm-copy ~/ghb-runs/warm-copies/ws2        # print: sends nothing
       python3 auto-run-wait.py build-m6-r1.json --warm-copy ~/ghb-runs/warm-copies/ws2 --go

   The print lists the copies rs1, l5s-m6-1, l5s-m6, l5s-r1-1, l5s-r1, and four saves. Handheld.
3. **Watch the first start** for a minute: `store prep_... new (0 pipelines)`, Total Pipeline Count 0, the prepass
   starts. A runner note `script_stopped` is a stop: read it first.

## When it's back (~16:05)
Copy `auto-...-build-m6-r1` into this folder, then at the desk:

    python3 -I automation/batch-l5s/proof.py PKG automation/batch-l5s/<auto-...-build-m6-r1> ~/Desktop/work/gbb-tools/stk [--write]
    python3 -I automation/batch-l5s/freeze.py PKG L5S3            # checks; --go on your OK: 32 folders, l5s3-01-32.json

Sitting 3 (32 starts, about 6.2 h) can start about 16:30 and end about 22:45, well before 05:00.

**The days after, at two stores a day:** Fri builds r2 + r3 by day, and sitting 4 runs that evening. Sat does the same
with r4 + r5, and sitting 5 ends L5S about 23:00 Sat. A pair's build (8 h 50) can't run overnight, since it would cross
05:00. So each day is the build from 07:00, then the sitting from about 16:30.
