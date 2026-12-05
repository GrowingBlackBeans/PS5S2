# T191 against T193 with nothing set, and a G6 pair, 18 Nov 2026: 24 starts on the load route (runs 1837 to 1860)

Four blocks of unset control starts, alternating T191 and T193 (T191 a, T193 a, T191 b, T193 b), to see whether T193's two failed entry checks were chance, then a six-start pair for the G6 group (EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1) on T191. All handheld on the load route. 24 run folders (runs 1837 to 1860); 20 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, resolution 1x, handheld (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`) where the kit set it, never to the owner's save.
- **Builds** are named by the binary each run booted: the boot trace's build date, and the store line's build number (= the eboot's size in bytes) where the log has one. A name like `T128/T129` means one binary that carried both kit names; `untagged (...)` is a binary no note names. Where a kit ran on a later binary than its plan named, the table shows the binary it booted.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  first control in this set (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged. Folders hold the files the run
  left: older runs have no `config.json`, and a start that never ran has only its report and result.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start (older builds print none).
- **Route:** the load route: the field, one big load into the area past the field, then about five minutes there; about 8.5 minutes a start.
- **Builds:** T191 in blocks a and b (5 and 4 starts), T193 in blocks a and b (5 and 4 starts), then the G6 pair on T191 (6 starts). The binary each start booted is shown in the table. Each block began with a fresh install, so its first start (CB0) is a throwaway.
- **Control (CB):** play settings v4.0 plus two test lines (the save discard and the fault log), frame ahead off, nothing else; the same in every block.
- **G6 pair:** G6 = control + EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1, strictly alternated with controls (CB1 G61 CB2 G62 CB3 G63).
- **Measures per start:** hang-watch lines, longest memory wait, black at the load, worst frame, time under 1 or 2 fps, fps before and after the load; for the G6 pair also the freeze in the first walk after the load and the time lost in hitches. The video was looked at after the load by a second reader.
- **Builds in this batch:** T191, T193.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1837 | t191-t193-blocks | CB0 (control, T191 block a) | T191 | handheld | load route | script end (520 s) | warm-up | no: warm-up start right after the install, logged but not judged by the kit's own rule |
| 1838 | t191-t193-blocks | CB1 (control, T191 block a) | T191 | handheld | load route | script end (507 s) | clean | yes |
| 1839 | t191-t193-blocks | CB2 (control, T191 block a) | T191 | handheld | load route | script end (513 s) | clean | yes |
| 1840 | t191-t193-blocks | CB3 (control, T191 block a) | T191 | handheld | load route | script end (514 s) | clean | yes |
| 1841 | t191-t193-blocks | CB4 (control, T191 block a) | T191 | handheld | load route | script end (522 s) | clean | yes |
| 1842 | t191-t193-blocks | CB0 (control, T193 block a) | T193 | handheld | load route | script end (512 s) | warm-up | no: warm-up start right after the install, logged but not judged by the kit's own rule |
| 1843 | t191-t193-blocks | CB1 (control, T193 block a) | T193 | handheld | load route | script end (507 s) | clean, one white flash | yes |
| 1844 | t191-t193-blocks | CB2 (control, T193 block a) | T193 | handheld | load route | script end (509 s) | clean, worst walk stop | yes |
| 1845 | t191-t193-blocks | CB3 (control, T193 block a) | T193 | handheld | load route | script end (533 s) | clean | yes |
| 1846 | t191-t193-blocks | CB4 (control, T193 block a) | T193 | handheld | load route | script end (516 s) | clean | yes |
| 1847 | t191-t193-blocks | CB0 (control, T191 block b) | T191 | handheld | load route | script end (516 s) | warm-up | no: warm-up start right after the install, logged but not judged by the kit's own rule |
| 1848 | t191-t193-blocks | CB1 (control, T191 block b) | T191 | handheld | load route | script end (516 s) | clean | yes |
| 1849 | t191-t193-blocks | CB2 (control, T191 block b) | T191 | handheld | load route | script end (512 s) | clean | yes |
| 1850 | t191-t193-blocks | CB3 (control, T191 block b) | T191 | handheld | load route | script end (512 s) | clean, shortest stall | yes |
| 1851 | t191-t193-blocks | CB0 (control, T193 block b) | T193 | handheld | load route | script end (539 s) | warm-up | no: warm-up start right after the install, logged but not judged by the kit's own rule |
| 1852 | t191-t193-blocks | CB1 (control, T193 block b) | T193 | handheld | load route | script end (524 s) | clean | yes |
| 1853 | t191-t193-blocks | CB2 (control, T193 block b) | T193 | handheld | load route | script end (512 s) | clean | yes |
| 1854 | t191-t193-blocks | CB3 (control, T193 block b) | T193 | handheld | load route | script end (512 s) | clean | yes |
| 1855 | g6-pair | CB1 (control) | T191 | handheld | load route | script end (511 s) | clean | yes |
| 1856 | g6-pair | G61 (EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1) | T191 | handheld | load route | script end (510 s) | better than its neighbours | yes |
| 1857 | g6-pair | CB2 (control) | T191 | handheld | load route | script end (511 s) | clean | yes |
| 1858 | g6-pair | G62 (EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1) | T191 | handheld | load route | script end (518 s) | better than its neighbours | yes |
| 1859 | g6-pair | CB3 (control) | T191 | handheld | load route | script end (530 s) | clean, one broken picture | yes |
| 1860 | g6-pair | G63 (EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1) | T191 | handheld | load route | script end (522 s) | worst of the six | yes |

## What each kit tested, and what it showed

**T191 against T193 (runs 1837 to 1854, 18 starts, 4 of them throwaway).** All 18 ended at script end, the store was reused every time, and the fingerprint of each start matched its build. Hang reports: 0 of 9 on each build. Longest memory wait: T191 2.1 to 5.2 s (median 2.8), T193 0.1 to 5.1 s (median 3.8), none over the gate's 5.8 s limit. One soft signal, no call: T193 spent longer under 2 fps at the load (median 15.9 s against 9.5 s without the throwaways), and black at the load was 35.6 s against 32.5 s; T191's own earlier history has 16.4 s, so this may be the good side of T191. Fps before and after the load was identical. On screen both builds count the same (about 17.8 and 17.6 new pictures a second before the load, 13.2 and 13.4 after it; capture was held at 20 a second). The second reader added that T193 had the worst stall of the 24 starts (run 1844: a near stop of about 10 s in the short walk after the load, 26 s under 2 fps at the load); one start, and the medians do not differ. T193 also prints a counter line for the JIT group 45 to 49 times a start that T191 never prints; it counts compiled-code entries, not waits. Guest panics while closing showed in 6 of 18 starts, on both builds.

**G6 pair on T191 (runs 1855 to 1860).** All six ended at script end. Only time lost in hitches carried over from the earlier hint: G6 7.8, 7.0 and 11.8 s against controls 11.9, 19.3 and 11.6 s. The freeze in the walk after the load and the mean fps did not separate (the earlier gap came from two bad controls), fps did not change, and the flagged events while standing were a person running past the camera, in controls too. G61 and G62 beat their neighbours on the load; G63, the closing start, was the worst of the six. A control (run 1859) showed a broken picture for about 2.5 s as the load ended, which no earlier read had mentioned. Verdict: the hint weakens; G6 is low priority.

## What it does not show

- That T193 is or is not slower than T191: 9 starts a side, one run of blocks, build and time are mixed, and the one soft signal is in the median of a noisy measure.
- Anything about T193 with a switch set: these are unset controls.
- That G6 does or does not help: three starts a side on one route.
- Docked full resolution, play longer than about ten minutes, later areas.

## Where the verdicts come from

Each block has a first desk read (hang reports, waits, black and under-2-fps per start, with the fingerprints checked) and a later second read that looked at the video of all 24 starts. The numbers come from those reads; per-start numbers beyond the waits are given only where they were written down. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
