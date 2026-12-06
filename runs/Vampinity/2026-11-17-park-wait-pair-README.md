# Park wait pair of 17 Nov 2026 (runs 1778 to 1783)

Six scripted starts, handheld, for waveydude's ask of 17 Nov: a control against `EDEN_UP_L1639_PARK_WAIT=1` with nothing else changed. The switch is our port of DuskDarf1's upstream PR #1639. That it helps the field walk, and the first numbers, are waveydude's find. These are the logs behind the numbers I gave in the channel that day, so you can read them with your own tools.

## Setup

- **Build:** T191 (eboot sha16 `c7a41ac1c9207bdf`, boot trace `01.219.028 (Nov 15 2026 20:47:19)`), base PS5, firmware 12.40.
- **Settings:** play settings v4.0 plus two test lines (`EDEN_TEST_DISCARD_SAVE=1`, `EDEN_UP_FAULT_LOG=1`). The PW starts add `EDEN_UP_L1639_PARK_WAIT=1` and nothing else. Handheld, 1x.
- **Store:** warm, `prep_5093ab9e reused (78735 pipelines)` in all six.
- **Route:** the field route. A save in the field, walked by minimap steering to the gate, the load into the next area, then about 300 s there with one short walk. `script.txt` in each folder is the route as it ran, the same file in all six.
- **Order:** CB1 PW1 PW2 CB2 CB3 PW3, each a fresh start of the app.

## The runs

| run | arm | how it ended | field fps | after the load fps | parked of every 600 waits |
|---|---|---|---|---|---|
| 1778 | CB1, control | script done | 19.20 | 13.47 | |
| 1779 | PW1, park wait | script done | 22.68 | 16.08 | 235 |
| 1780 | PW2, park wait | script done | 22.19 | 15.17 | 228 |
| 1781 | CB2, control | script done | 19.02 | 13.63 | |
| 1782 | CB3, control | script done | 19.02 | 13.29 | |
| 1783 | PW3, park wait | script done | 22.45 | 16.06 | 236 |

The fps is the app's own counter, the `nx2:vi2 5 s` lines in the log, frames summed over seconds summed, whole 5 s lines only.

- **Field** = from 8 s after the field shows (`EDEN_TEST wait_met line=46` in stderr) to the load mark (`wait_met line=92`).
- **After the load** = from 100 s after the load mark to the script's end (`script_end line=102`). Nearly all of that is standing still.

## What the pair showed

- Field walk about 19.1 without the line and 22.4 with it. After the load 13.5 against 15.8. The two sides do not overlap in either window, three starts a side.
- The switch was on in all three PW starts and in no control. Each PW log has the start line once (`EDEN_UP_L1639_PARK_WAIT=1: frame fence waits park ...`) and 16 count lines. It parked about 4 of every 10 waits. The rest are counted as "not on a guest thread". Why so many are, I do not know yet.
- All six ran to the script's end. No crash file, no hang watch report, no memory wait lost.
- One thing to know: PW1's log has a guest abort (`Userspace PANIC!`) 17 s after the script's end, while the app was being closed. The second read found the same kind of line in 17 of 80 finished starts without the switch on this build, so I do not put it on the switch.
- Everything else was equal: one settings line differs, and the build line, the store line, the script and the config are the same in all six.

## What it does not show

- Three against three, handheld, one route. No docked start, no town walk, no second load, no long session.
- The numbers are the log counter. That is not the same as new pictures on screen. A picture count, flash counts and the load figures of this pair were read once and not checked a second time, so they are not in this note.
- What park wait does docked is in my later report-backs. It is not in my play settings.

## Files

Each folder has `eden_log.txt.gz`, `stderr.log.gz`, `heap.log.gz`, `env.txt`, `script.txt`, `config.json`, `boot-trace.txt`, `report.txt`, `result.json`, `declared.json` and `run.json`. No video and no pictures.

Packed with `tools/stk/pack_run.py` (run contract v1, format 1), the same way as my docked set of 19 Nov: `report.txt` and `result.json` go through the same scrub, and my wrapper adds a few privacy rules of its own on top. `declared.json` has the arm and the intent. The redactions are counted in each `run.json`: the console user number (the pad lines go whole), the save-profile id wherever it shows, the launcher's profile line, the save's name in the script's comment and the other titles in `config.json`. Time stamps and numbers are unchanged.

The `derived` block in each `run.json` is the shared scorer's own reading of the logs. Its fps figures use its own windows, not the two above, and I did not check them. My bench's automatic figures are in `report.txt` and `result.json`, also not checked. Neither is where the numbers of this note come from.
