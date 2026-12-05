# The whole-game shader store kit, first pass, 22 Nov 2026: T191 keep and proof starts, the T206 set pass and reuse check (runs 2321 to 2324)

The whole-game shader store kit, first pass: a keep start on T191, the set pass on T206 that builds T206's whole-game store, a reuse check on T206 and a proof start on T191. 4 run folders (runs 2321 to 2324); 3 counted. Each folder holds the logs as they came off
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
- **Route:** the standard route (works-run1397) in all four starts.
- **Starts:** KC1 (T191, the plain control right before the install), SS1 (T206 with the whole-game shader set pass on:
  `EDEN_UP_SHADER_SET=1`, `EDEN_UP_SHADER_SET_PREPASS=1` and its lines, a pass limit of 8,400 s, see `arm_lines`),
  RC1 (T206 plain with `EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1`, reads the store back) and PC1 (T191 proof start).
  The control env is play settings v4.0b + `EDEN_TEST_DISCARD_SAVE=1` + `EDEN_UP_FAULT_LOG=1`.
- **Stores:** T191 uses prep_5093ab9e; T206 uses prep_c7869791, which held 3,784 records at SS1's boot.
- **Builds in this batch:** T191, T206.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2321 | t203s | KC1 (keep start, T191) | T191 | standard | script end (515 s) | clean; store kept | yes |
| 2322 | t203s | SS1 (set start: the whole-game shader set pass, T206) | T206 | standard | script stopped (8783 s) | set pass stopped at its time limit; store PARTIAL | no: never reached gameplay: the title wait ran out after the long pass, so the route never ran; its measure, the set pass, was read in full |
| 2323 | t203s | RC1 (reuse check, T206) | T206 | standard | script end (509 s) | clean; store read back whole | yes |
| 2324 | t203s | PC1 (proof start, T191) | T191 | standard | script end (524 s) | clean; store kept | yes |

## What each kit tested, and what it showed

**T203s, 22 Nov: can one long set start build T206's whole-game shader store?** The kit's gate word is
**PARTIAL**, and both reads hold it. The pass ran 8,317 s on its keys and stopped itself at its own 8,400 s limit: it
took 69,960 of 74,956 keys (69,956 kept, 4 failed) and left 4,996. The store prep_c7869791 went from 3,784 to
**73,744 records, 677 MiB**. That passes the kit's COMPLETE floors (40,000 records, 400 MiB, at most 5 in 100 not
kept); its only reason for PARTIAL is the time limit. From about 2,150 s on the pass ran at a steady 8.5 to 9.8 keys a
second. RC1, the plain T206 start after it, read all 73,744 back and ran clean.

T191's own store was not harmed, as far as sizes and counts can show: prep_5093ab9e had the same byte sizes in all
three store lists and was reused with 78,740 pipelines in both KC1 and PC1. Files that the store shares with play did
change (the set file was made again, the driver's pipeline cache was rewritten, its disk cache took 15,623 new
entries).

SS1 itself was clean as far as the logs show: lowest free memory in the pass 8,818 MB, 0 heap give-ups, 0 Hang watch,
no crash report, all 13 pass threads ended before the game began. But the game opened very slowly after the long
pass (the movie at +150 s against +25 s in RC1, 60 fps at +183 s), the route's first wait (the title, 180 s) ran out,
and the route never ran. The cause is not in the logs. The second pass that finished the store ran on 23 Nov
(runs 2389 to 2392, in the week of 23 to 29 Nov).

## What it does not show

- The store's contents: only sizes and counts were compared, not content hashes.
- Why the game opened so slowly after the pass.
- Anything about memory or crashes on the route after a set pass (SS1's route never ran).
- Nothing here changes a play setting.

## Where the verdicts come from

The kit's gate file and set-result file, read on 22 Nov, with a second, sceptical read that recounted every
number from the logs (where the reads differed, the second read wins). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
