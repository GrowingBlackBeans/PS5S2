# T198 rerun, 20 Nov 2026: five read and submit switches against ten controls, handheld (runs 2179 to 2200)

A rerun of the T198 handheld kit: 22 starts on the T198 build, play settings v4.0 plus the kit's two test lines, short stand route, 20 Nov. It repeats 19 Nov's starts (some of which a full disk cost) with ten controls and first runs of R2, R3 and X1. 22 run folders (runs 2179 to 2200); 22 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, handheld (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start.
- **Route:** the save loads in the field, the script walks to the gate, the big load starts, then a short look and a short walk in the area past the field, standing; the short stand route ends about 200 s after the load (script ends at 405 to 434 s).
- **Kit:** T198 build, handheld, 22 starts in three lists: entry (CE1), arms1 (9 starts) and arms2 (12 starts). The pipeline store was the owner's warm store (78,737 pipelines) in every start. Play settings v4.0, not v4.0b.
- **Arms:** controls CE, CR and CB set nothing new. S1 skips exact empty submits. P1 answers the play report call. R0 is the read-skip check only, R1 skip 1 with the check, R2 skip 1 alone, R3C skip 2 with the check, R3 skip 2 alone. X1 gives the exclusive monitor its own line. Switch lines are in each arm label.
- **Fairness:** a control stands between the two starts of every arm, never more than two arm starts in a row, arms rotate through places, and every arm verdict compares only with this run's 10 controls (19 Nov appears only where it says so).
- **Builds in this batch:** T198.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2179 | t198r | CE1 (entry control: handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (426 s) | clean, entry control | yes |
| 2180 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (413 s) | clean, control | yes |
| 2181 | t198r | S1 (exact empty submits on: EDEN_UP_EXACT_EMPTY_SUBMITS=1) | T198 | handheld | short stand | script end (412 s) | clean, switch acted | yes |
| 2182 | t198r | P1 (play report call answered: EDEN_UP_E909_PREPO_10500=1) | T198 | handheld | short stand | script end (413 s) | clean, error line gone | yes |
| 2183 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (425 s) | clean, 2 broken pictures | yes |
| 2184 | t198r | R0 (read-skip check only: EDEN_UP_L1479_READ_SKIP_CHECK=1) | T198 | handheld | short stand | script end (405 s) | clean, check only | yes |
| 2185 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (417 s) | clean, 2.8 s black | yes |
| 2186 | t198r | P1 (play report call answered: EDEN_UP_E909_PREPO_10500=1) | T198 | handheld | short stand | script end (420 s) | clean, fastest load | yes |
| 2187 | t198r | R1 (read skip =1 with the check: EDEN_UP_L1479_READ_SKIP=1 + EDEN_UP_L1479_READ_SKIP_CHECK=1) | T198 | handheld | short stand | script end (434 s) | clean, check clean | yes |
| 2188 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (422 s) | clean, control | yes |
| 2189 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (411 s) | clean, no waits | yes |
| 2190 | t198r | R3C (read skip =2 with the check: EDEN_UP_L1479_READ_SKIP=2 + EDEN_UP_L1479_READ_SKIP_CHECK=1) | T198 | handheld | short stand | script end (407 s) | clean, check clean | yes |
| 2191 | t198r | R2 (read skip =1 alone: EDEN_UP_L1479_READ_SKIP=1) | T198 | handheld | short stand | script end (411 s) | clean, skipped nothing | yes |
| 2192 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (407 s) | clean, control | yes |
| 2193 | t198r | R3 (read skip =2 alone: EDEN_UP_L1479_READ_SKIP=2) | T198 | handheld | short stand | script end (409 s) | clean, skip acted | yes |
| 2194 | t198r | X1 (own line for the exclusive monitor: EDEN_UP_L1331_OWN_LINE=1) | T198 | handheld | short stand | script end (411 s) | clean, switch on | yes |
| 2195 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (408 s) | clean, control | yes |
| 2196 | t198r | X1 (own line for the exclusive monitor: EDEN_UP_L1331_OWN_LINE=1) | T198 | handheld | short stand | script end (408 s) | clean, switch on | yes |
| 2197 | t198r | R3 (read skip =2 alone: EDEN_UP_L1479_READ_SKIP=2) | T198 | handheld | short stand | script end (410 s) | clean, skip acted | yes |
| 2198 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (421 s) | clean, control | yes |
| 2199 | t198r | R2 (read skip =1 alone: EDEN_UP_L1479_READ_SKIP=1) | T198 | handheld | short stand | script end (409 s) | clean, skipped nothing | yes |
| 2200 | t198r | CE/CR/CB control (plain handheld, play settings v4.0 + the kit's two test lines) | T198 | handheld | short stand | script end (428 s) | clean, control | yes |

## What each kit tested, and what it showed

**All 22 starts** ran to the script end: no crash, no freeze, 0 lost memory waits, last try armed and never used, no heap give-up. 10 controls: back to 12 fps in 47 to 79 s, load black 27.6 to 40.2 s, field 18.95 to 19.45 pictures a second.

**Verdict by the rule** (harm = outside the controls in both starts, gain = 3 against 3): no arm meets either. A few single starts step outside the controls on one load measure and the controls' own spread covers them.

**P1** answers the call: the "unimplemented function 10500" error line is gone in all 3 P1 starts and present in all 20 others. At the quit the error code without the crash line came in P1c but not P1b. Only 5 of 22 starts logged the quit code at all, so the fair count is 1 of 2 P1 starts against 0 of 3 others today, 2 of 3 against 0 of 8 over both days. A lead, not a rule. No load direction.

**R2** skipped nothing (291,011 and 264,833 reads all took both locks), so nothing can be said for it on this route; the check's buffer half compared 0 reads for the second day running. **R3** is the read arm that acts: 264,385 and 277,697 reads skipped the texture lock, the check found 0 bad answers in 275,752, 321,966 and 273,615 compared reads, and reads handed to the back fell to 135 and 136 against 616 to 730 in the controls. No speed gain shown. The check ran in R0, R1 and R3C, not in R3's own starts.

**S1** acted (16,384 flushes skipped by 292 s) with no gain; its best load on 19 Nov did not repeat. **X1** was on, shows no count line and no gain; its black of 44.5 s in one start is above all controls.

**Pictures.** Broken pictures came in 3 of 10 controls and 2 of 12 arm starts, mostly in the town at 164 to 167 s after the load, each on a render target stand-in line, so they do not point at an arm. A 2.8 s plain black in CR3 shows the game running on through it, likely capture or signal.

## What it does not show

- A gain or harm from any of the five switches on this route (every arm is inside the controls).
- Docked behaviour, play settings v4.0b, the play build, play past about 200 s after the load, a second load, indoors or a later area.
- Anything on the buffer half of the read switches: it compared 0 reads, and R2 skipped nothing.
- R3's own answers under the check, or any X1 count line.
- Broken pictures away from the flagged moments (the rest of each video was not looked at).

## Where the verdicts come from

The kit's own read of these starts and a second, sceptical read that recounted every start from the raw logs and looked at the flagged video moments. The second read wins where they differ: the P1 quit count now uses only the starts that logged the code, and the R3 check is said to cover the check starts only. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
