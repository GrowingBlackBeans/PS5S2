# Plain docked starts on play settings v4.0b, 20 and 21 Nov 2026 (twelve runs)

A first set of the docked starts my report-backs of 21 Nov lean on. "Plain" means play settings v4.0b plus the two test lines and no switch under test. v4.0b is v4.0 plus `EDEN_NX2_TC_SUPERSEDED=1` and `EDEN_UP_DRAIN_TO_POOL=1`.

What is here:

- the eleven plain starts on T191 that were not in the repo yet. With seven of 19 Nov that are already on main (runs 2009, 2014, 2016, 2028, 2029, 2032 and 2033) they are the 18 plain docked T191 starts I counted, none of which crashed. Those seven are filed there as "the pair" arm: they ran before v4.0b went live, with the same settings lines;
- run2168, the one plain docked start that crashed. It ran on T202, a test build.

Not here yet: the other 36 plain docked starts of my count of 55 (on T199, T201 and T202), and every start with a switch under test.

## Setup

- **Builds:** T191 (eboot sha16 `c7a41ac1c9207bdf`, boot trace `01.219.028 (Nov 15 2026 20:47:19)`) for eleven starts. T202 (eboot sha16 `5d41f6cca37cc387`, boot trace `01.219.028 (Nov 19 2026 19:05:33)`) for run2168. Base PS5, firmware 12.40.
- **Settings:** play settings v4.0b plus two test lines (`EDEN_TEST_DISCARD_SAVE=1`, `EDEN_UP_FAULT_LOG=1`), the same in all twelve. Docked, 1x.
- **Store:** warm, `prep_5093ab9e reused`, 78735 pipelines on 20 Nov and 78737 on 21 Nov.
- **Routes**, each as `script.txt` in the run's folder:
  - the field route: a save in the field, walked by minimap steering to the gate, the big load, then about 300 s in the town with one short walk;
  - the long stand: the same route with the stand in the town stretched to about 10 minutes, no input after the short walk;
  - the indoor route: the same route up to the short walk, then through the door of a building in the town, up to a person, one talk, then about a minute indoors.

## The runs

| run | date | kit and start | build | route | how it ended |
|---|---|---|---|---|---|
| 2168 | 20 Nov | T202 reach kit, control DC3 | T202 | field | crash 235 s after the app started |
| 2176 | 20 Nov | T203 store kit, control KC1 | T191 | field | script done |
| 2178 | 20 Nov | T203 store kit, proof start PC1 | T191 | field | script done |
| 2262 | 21 Nov | long stand and indoor kit, I1 | T191 | indoor | script done, near freeze indoors |
| 2263 | 21 Nov | long stand and indoor kit, L1 | T191 | long stand | script done |
| 2264 | 21 Nov | long stand and indoor kit, I2 | T191 | indoor | script stopped: it missed the door |
| 2265 | 21 Nov | long stand and indoor kit, L2 | T191 | long stand | script done |
| 2266 | 21 Nov | long stand and indoor kit, L3 | T191 | long stand | script done |
| 2273 | 21 Nov | walk hitch kit, control WC1 | T191 | field | script done |
| 2275 | 21 Nov | walk hitch kit, control WC2 | T191 | field | script done |
| 2277 | 21 Nov | walk hitch kit, control WC3 | T191 | field | script done |
| 2279 | 21 Nov | walk hitch kit, control WC4 | T191 | field | script done |

## What they showed

- **run2262 (I1), the near freeze indoors.** The only one of my docked starts that went through a second load. After the door and the walk up to the person the picture fell to 1 fps or less and stayed there for about the last 80 s the test saw. The worst single frame was 13.8 s. The largest free block of memory was down to 0 MiB. The log has 25 hang watch lines from 287 s after the load mark on. No crash file, the talk did open, and the app log ends without its closing lines. It was not seen to recover. One start, so a lead.
- **run2263, run2265, run2266 (L1 to L3), the long stand.** About 10 minutes standing in the town held 12.3 to 14.3 fps by the log counter, minute by minute, and the longest single frame after load +240 s was 228 ms. No crash and no hang watch report in any of the three.
- **run2264 (I2).** It missed the door, so the script stopped at its door check (`EDEN_TEST wait_timeout line=148`). It had one still picture of 9.5 s in the town right after the short walk. No crash.
- **run2168 (DC3), the one crash.** `SIGSEGV` on `CPUCore_0`, 235 s after the app started, about 36 s after the load mark, with the largest free block at 0 MiB (`crash-20261120-120642.txt`). Read the crash copy of stderr for its last seconds, the plain `stderr.log` stops about 6 s earlier. The crash copy ends with a memory wait of 10,058 ms on that thread that was lost (`EDEN_UP_FAULT_NAMED end ... outcome=lost`) and a lost last try.
- **The six kit starts on T191 (KC1, PC1, WC1 to WC4)** ran to the script's end with no crash file. They are here for the count. Their kits' own results are not in this note.
- WC2 and WC3 each log a guest abort (`Userspace PANIC!`) 14 and 16 s after the script's end, while the app was being closed.

## What it does not show

- Long play, fights, many area changes. The longest stretch here is about 10 minutes of standing with no input.
- Indoors beyond one start. The second indoor start never got through the door.
- A crash rate. One crash in 55 is a count over four builds, nearly all of it the field route, and 36 of those 55 starts are not packed yet.

## Files

Eleven files per run: `eden_log.txt.gz`, `stderr.log.gz`, `heap.log.gz`, `env.txt`, `script.txt`, `config.json`, `boot-trace.txt`, `report.txt`, `result.json`, `declared.json` and `run.json`. run2168 has four more: its crash report and the crash copies of the three logs as `.gz`. No video and no pictures.

Packed with `tools/stk/pack_run.py` (run contract v1, format 1), the same way as my docked set of 19 Nov: `report.txt` and `result.json` go through the same scrub, and my wrapper adds a few privacy rules of its own on top. `declared.json` has the kit, the start and the intent. Where it quotes my bench's "not valid" label, that is the stall at the big load on the field route and the long stand, the near freeze for run2262 and the missed door for run2264. The starts are read as this note says. The redactions are counted in each `run.json`. Time stamps and numbers are unchanged.

The `derived` block in each `run.json` is the shared scorer's own reading of the logs. It compares each env with the v4.0 control's env, as for my 19 Nov set, so for all twelve it names the two v4.0b lines as the difference and marks the env as not a control's. That is the scorer's label for v4.0b, not a fault in these starts. Its fps figures use its own windows and I did not check them. My bench's automatic figures are in `report.txt` and `result.json`, also not checked. Neither is where the numbers of this note come from.
