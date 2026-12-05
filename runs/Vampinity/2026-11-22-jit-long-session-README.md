# The single-compile JIT switch in a long session (N4), 22 Nov 2026, T201 with play settings v4.0b, 4 against 4 (runs 2335 to 2342)

The single-compile JIT switch (`EDEN_UP_JIT_ONE_COMPILE=5`) in a long session: T201 with play settings v4.0b, docked, 4 against 4, alternating, control first, about 10 minutes in the town. 8 run folders (runs 2335 to 2342); 8 counted. Each folder holds the logs as they came off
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
- **Route:** the field, the big load into the town, then about 8 minutes in the town with a short walk every 2
  minutes and a label look at the end.
- **Arms:** C = play settings v4.0b + `EDEN_TEST_DISCARD_SAVE=1` + `EDEN_UP_FAULT_LOG=1` + `EDEN_UP_JIT_GROUP_STATS=1`;
  J = C + `EDEN_UP_JIT_ONE_COMPILE=5`. Order C1 J1 C2 J2 C3 J3 C4 J4.
- **Main measure, named before the run:** free memory late in the session (walk 3 to the end, load +400 to +606 s),
  then images created, then frames of 1 s and of 5 s or more.
- **Store:** every start reused prep_5093ab9e (78,740 pipelines) with T201's build number.
- **Builds in this batch:** T201.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2335 | n4 | C1 (control + EDEN_UP_JIT_GROUP_STATS=1) | T201 | town walks | script end (824 s) | clean | yes |
| 2336 | n4 | J1 (+ EDEN_UP_JIT_ONE_COMPILE=5) | T201 | town walks | script end (829 s) | clean | yes |
| 2337 | n4 | C2 (control + EDEN_UP_JIT_GROUP_STATS=1) | T201 | town walks | script end (852 s) | clean | yes |
| 2338 | n4 | J2 (+ EDEN_UP_JIT_ONE_COMPILE=5) | T201 | town walks | script end (823 s) | clean | yes |
| 2339 | n4 | C3 (control + EDEN_UP_JIT_GROUP_STATS=1) | T201 | town walks | script end (831 s) | clean | yes |
| 2340 | n4 | J3 (+ EDEN_UP_JIT_ONE_COMPILE=5) | T201 | town walks | script end (828 s) | clean; one hitch in the town | yes |
| 2341 | n4 | C4 (control + EDEN_UP_JIT_GROUP_STATS=1) | T201 | town walks | script end (837 s) | clean | yes |
| 2342 | n4 | J4 (+ EDEN_UP_JIT_ONE_COMPILE=5) | T201 | town walks | script end (820 s) | clean | yes |

## What each kit tested, and what it showed

**N4, 22 Nov, T201: does the single-compile JIT switch free memory in a long session?** The rule's word is
**CANDIDATE on the log half, and it is thin.** The JIT saving repeated: J's JIT pool peaked at 432 MiB in every start,
C's at 496, 496, 496 and 480, and lost compiles (code compiled twice because two cores raced) went from about 115,000
to 120,000 a start down to 2 to 4. Free memory in total late in the session was higher in J in all 4 rounds, but only
by 2 to 11 MiB (in one piece higher in 3, tied in round 3), far less than the 48 to 64 MiB the pool saved; both arms
still touched 0 to 4 MiB at times. Images created: +3.4 % in J over the kit (inside its 5 % bound), but +21 % in round 3
and +14 % in round 4.

What makes it thin: the late stand-in tie (J 1 against C 1) holds only because C2's group came 12 s after its script
had ended; cut there, it is J 1 against C 0 and the rule says HOLD. J3 had the kit's one felt hitch, at load +250 to
+270 (a 4.8 s frame, about 20 s of slow play, 7 memory waits of 1 s or more), outside the late window the measure
reads; no C start had a frame of 1 s or more. C4's end look differs from the other seven, so whether round 4 is a
like-for-like pair is for the video. No crash, hang or lost wait in any start.

## What it does not show

- The pictures: J3's hitch, C2's close and C4's walks are still to be looked at on the video.
- Any speed claim: none is made.
- The play build: T191 lacks the switch, so this is a reason to plan a build that carries it and test again, not a
  play change.

## Where the verdicts come from

The kit's read of 22 Nov (its own reader, run as it was and with the corrected clocks) with a second, sceptical
read that recounted every number (where the reads differed, the second read wins). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
