# Never-run screening round 1A, 22 Nov 2026: 8 switches in 3 arms on T191 with play settings v4.0b (runs 2309 to 2320)

Never-run screening round 1A: 8 switches that had never run on the console, in 3 arms, on the play build T191 with play settings v4.0b, docked, standard route. These are starts 3 to 14 of the kit's 14; starts 1 and 2 (K1 and A1a, runs 2307 and 2308, 21 Nov) are not in this PR. 12 run folders (runs 2309 to 2320); 12 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, docked. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`),
  never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment: nobody has
  looked at these kits' pictures by eye yet.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start.
- **Route:** the standard route (works-run1397): the field walk, the big load, the town with the short walk.
- **Kit:** 14 starts in 5 chunks, a control in every chunk: K1 A1a A2a | A3a K2 A1b | A2b A3b K3 | K4 A2c A3c | A1c K5.
  K = play settings v4.0b + `EDEN_TEST_DISCARD_SAVE=1` + `EDEN_UP_FAULT_LOG=1`; an arm = K + its lines. Each arm start
  is read against its own chunk's control. This folder set holds runs 2309 to 2320 (A2a to K5); `declared.json`'s
  `arm_lines` are taken against K2, the first control in it.
- **Arms:** A1 = `EDEN_GPU_FENCE=balanced`, `EDEN_NX2_MME_NATIVE=1`, `EDEN_GUEST_SWAP_ALL_POOLS=1`,
  `EDEN_UP_L1016_TIMING_SLEEP=1` (+ `EDEN_UP_L1016_STATS=1`). A2 = `EDEN_UP_TEX_SHARE=1` (+ `_MIB=2560`),
  `EDEN_UP_INSTANCE_RUNS=1`, `EDEN_UP_LOOP_SKIP=1`, `EDEN_UP_BOOT_ALL_STATES=1`. A3 = `EDEN_NX2_VSYNC_HZ=120`.
- **Speed** is the kit's own window: the field from the field mark + 10 s to the load, after the load from back to
  12 fps to the end - 10 s.
- **Store:** every start reused prep_5093ab9e (78,740 pipelines).
- **Builds in this batch:** T191.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2309 | nr1 | A2a (control + EDEN_UP_TEX_SHARE=1, EDEN_UP_TEX_SHARE_MIB=2560, EDEN_UP_INSTANCE_RUNS=1, EDEN_UP_LOOP_SKIP=1, EDEN_UP_BOOT_ALL_STATES=1) | T191 | standard | script end (508 s) | clean | yes |
| 2310 | nr1 | A3a (control + EDEN_NX2_VSYNC_HZ=120) | T191 | standard | script end (516 s) | clean | yes |
| 2311 | nr1 | K2 (control) | T191 | standard | script end (518 s) | clean | yes |
| 2312 | nr1 | A1b (control + EDEN_GPU_FENCE=balanced, EDEN_NX2_MME_NATIVE=1, EDEN_GUEST_SWAP_ALL_POOLS=1, EDEN_UP_L1016_TIMING_SLEEP=1, EDEN_UP_L1016_STATS=1) | T191 | standard | script end (540 s) | clean; slower | yes |
| 2313 | nr1 | A2b (control + EDEN_UP_TEX_SHARE=1, EDEN_UP_TEX_SHARE_MIB=2560, EDEN_UP_INSTANCE_RUNS=1, EDEN_UP_LOOP_SKIP=1, EDEN_UP_BOOT_ALL_STATES=1) | T191 | standard | script end (545 s) | clean | yes |
| 2314 | nr1 | A3b (control + EDEN_NX2_VSYNC_HZ=120) | T191 | standard | script end (516 s) | clean | yes |
| 2315 | nr1 | K3 (control) | T191 | standard | script end (512 s) | clean | yes |
| 2316 | nr1 | K4 (control) | T191 | standard | script end (513 s) | clean | yes |
| 2317 | nr1 | A2c (control + EDEN_UP_TEX_SHARE=1, EDEN_UP_TEX_SHARE_MIB=2560, EDEN_UP_INSTANCE_RUNS=1, EDEN_UP_LOOP_SKIP=1, EDEN_UP_BOOT_ALL_STATES=1) | T191 | standard | script end (532 s) | clean | yes |
| 2318 | nr1 | A3c (control + EDEN_NX2_VSYNC_HZ=120) | T191 | standard | script end (522 s) | clean; one Hang watch event in the load | yes |
| 2319 | nr1 | A1c (control + EDEN_GPU_FENCE=balanced, EDEN_NX2_MME_NATIVE=1, EDEN_GUEST_SWAP_ALL_POOLS=1, EDEN_UP_L1016_TIMING_SLEEP=1, EDEN_UP_L1016_STATS=1) | T191 | standard | script end (530 s) | clean; slower | yes |
| 2320 | nr1 | K5 (control) | T191 | standard | script end (519 s) | clean | yes |

## What each kit tested, and what it showed

**NR1, 21 and 22 Nov, T191 + v4.0b: do any of 8 switches that never ran show a gain or a harm on the standard
route?** The read used all 14 starts; the numbers below are for all 14, with the 12 in this PR named where they differ.
All 14 ran to the script end, clean, on the play store; 0 crashes, 0 lost waits, 0 stores emptied.

**A1 is slower, and the kit's reader missed it.** All 3 A1 starts are below all 5 controls, in the field and after the
load: field 15.78 to 16.44 fps against 18.69 to 18.98, after the load 11.93 to 12.06 against 13.20 to 13.93. Against
each start's own control that is -2.70 in the field and -1.42 after the load on average; the screen count agrees. In
this PR: A1b and A1c, both below the 4 controls here (K2 to K5). The reader printed "nothing seen on this route"
because its rules had no case for a speed loss; the read and the second read call it a loss of the arm, member not
known, and the next step is to split A1 (each switch alone). The second read got the same loss with a second window
choice, so it does not depend on the window. Nothing else in A1 was worse: no crash, no Hang watch, no late stand-in.

**A2 ran with no gain.** All four switches printed their own lines and acted (INSTANCE_RUNS and LOOP_SKIP merged
94,087 to 115,400 runs and left 50 to 55 M writes unsent a start; TEX_SHARE's collector half gave the images a pass in
1,451 to 2,028 frames a start). Field speed against each start's own control: +0.30, -0.21, -0.23. TEX_SHARE's
format half never ran: it sits behind `EDEN_NX2_UNEVEN_MIPS_RGBA8`, which v4.0b does not set.
`EDEN_UP_BOOT_ALL_STATES` read 0 records in 3 of 3 starts, which the kit's rule (written before the run) says means
retire, on T191's store.

**A3 gave nothing.** Field -0.13 and after the load -0.18 fps on average against its own controls. The switch has no
own line, and no log line separates A3 from the controls, so taking is not shown: a retire. Two of 3 starts had small
slow-load signs (the black at the load and the worst load frame past every control, and in A3c the kit's only Hang
watch event, inside an 11.6 s load frame); the kit's notes call a lead by chance likely here.

## What it does not show

- Which A1 switch makes it slower: all four ran together.
- Whether `EDEN_NX2_VSYNC_HZ=120` took at all.
- Pictures: nobody has looked at any arm by eye; the flash detector put no arm above every control in 2 of 3 starts.
- Changes smaller than about 4 to 5 %: "no gain" for A2 and A3 means no gain this big.
- Long play, the indoor route, handheld. Nothing here changes a play setting.

## Where the verdicts come from

The kit's read of 22 Nov (its gate file, its own reader and a line reader of the logs), with a second, sceptical
read that recounted every speed with its own parser (where the reads differed, the second read wins). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
