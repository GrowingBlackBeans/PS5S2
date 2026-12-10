# M1 batch: the run order (from 20 Nov 2026)

**Runs after the 1211 cost test (`sessions/2026-11-20/findings/1211-COST.md`, moved first on 20 Nov). Reinstall `alpha-T186/` before C1.**

These starts form one batch, under Vampinity's condition 4 (PR #27): at least 10 controls, interleaved, all from the
same restored cache, and shared by every M1 arm. M1A1-4 (all crashed in the load past the gate) were run earlier the
same day from the same `warm-restore/`, and they are read in this batch too.

**Every start:**
1. Step 0, the restore.
2. Rename `logs`.
3. Create `test-boot-once`.
4. The save as the newest entry.
5. The script as `field-to-past-field.txt`.
6. The run's `env.txt` over `PPSA98515/env.txt`.
7. Press nothing.
8. Quit 6 minutes after the black, or leave it if it crashes.
9. Copy the logs back, flat.

Each folder's header lists them.

Run the starts in this order, top to bottom. Don't swap them: the order is what cancels out drift over the day.
C1 is the smoke start: it must show every swap unit's proof line.

The units: **P** pressure pack, **R** pack on refusal, **C** reclaim, **A** swap ahead, **T** cold time. In the
pattern column, `+` = the line is kept and `-` = it's removed. The swapper (`EDEN_GUEST_SWAP=3`) is on in every start.

| # | folder | what | P R C A T | done |
|---|---|---|---|---|
| 1 | runM1-01-C1 | control 1 (smoke) | + + + + + | 21 Nov: through the load, all four proof lines, gate within the noise |
| 2 | runM1-02-S1 | split S1 | + + - + + | 21 Nov: through the load, reclaim absent (0 lines), P R A present, gate within the noise |
| 3 | runM1-03-C2 | control 2 | + + + + + | 21 Nov: through the load, all four proof lines, 1,366 MiB at the black |
| 4 | runM1-04-S2 | split S2 | - + + - + | 21 Nov: through the load; P and A gone, R and C act; 873 MiB at the black |
| 5 | runM1-05-C3 | control 3 | + + + + + | 21 Nov: NOT COUNTED, cold: the restore did not upload (store new, 0 pipelines); rerun needed |
| 6 | runM1-06-S3 | split S3 | + - + + - | 21 Nov: warm, through the load; R gone, reclaim up (276 slots); 1,309 MiB at the black |
| 7 | runM1-07-C4 | control 4 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 1,139 MiB at the black |
| 8 | runM1-08-S4 | split S4 | - + - + + | 21 Nov: warm, through the load; P and C gone, R A act; 838 MiB at the black |
| 9 | runM1-09-C5 | control 5 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 1,106 MiB at the black |
| 10 | runM1-10-S5 | split S5 | - - + - + | 21 Nov: warm, through the load; P R A gone, reclaim 458 slots; 911 MiB at the black |
| 11 | runM1-11-C6 | control 6 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 1,272 MiB at the black |
| 12 | runM1-12-S6 | split S6 | - - - + - | 21 Nov: warm, through the load; P R C T gone; 1,042 MiB at the black; worst frame 6.9 s, 33 refusals |
| 13 | runM1-13-C7 | control 7 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 1,241 MiB at the black |
| 14 | runM1-14-S7 | split S7 | + - - - + | 21 Nov: warm, through the load; R C A gone; 1,195 MiB at the black; 32 refusals |
| 15 | runM1-15-C8 | control 8 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 986 MiB at the black (lowest control) |
| 16 | runM1-16-S8 | split S8 | + + - - - | 21 Nov: warm, through the load; C A T gone; 1,082 MiB at the black; 3 refusals |
| 17 | runM1-17-C9 | control 9 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 1,260 MiB at the black |
| 18 | runM1-18-S9 | split S9 | + + + - - | 21 Nov: warm, through the load; A T gone; 1,341 MiB at the black |
| 19 | runM1-19-C10 | control 10 | + + + + + | 21 Nov: warm, through the load, all four proof lines, 1,224 MiB at the black |
| 20 | runM1-20-S10 | split S10 | - + + + - | 21 Nov: warm, through the load; P T gone; 974 MiB at the black |
| 21 | runM1-21-C11 | control 11 | + + + + + | 21 Nov: warm, through the load; 1,185 MiB at the black; 10th counted control |
| 22 | runM1-22-S11 | split S11 | + - + + + | 21 Nov: warm, through the load; R gone; 1,270 MiB at the black; left running ~2 h after the script |
| 23 | runM1-23-C12 | control 12 | + + + + + | 21 Nov: warm, through the load; 1,174 MiB at the black; 11th counted control |
| 24 | runM1-24-S12 | split S12 (the swapper alone) | - - - - - | 21 Nov: warm, through the load; all five gone; 929 MiB at the black; 32 refusals, worst frame 7.4 s |
| 25 | runM1-25-C3r | control 3, rerun (C3 ran cold) | + + + + + | 21 Nov: warm, through the load; 1,176 MiB at the black; 12th counted control |

There are 24 starts, plus the C3 rerun at the end (25; the user, 21 Nov: C3 ran cold and is not counted), about 4-5 hours with the restores. The design and the decision rules are in `M1-DESIGN.md`,
"M1A-S".
