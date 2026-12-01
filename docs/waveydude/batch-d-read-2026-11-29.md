# Batch D on the 9.40: the three wait settings (29 Nov 2026)

Vampinity's batch D, run on waveydude's base PS5 on 9.40, read against its own controls only (D-RULES, "Read against your own controls only").

**Result: no arm harms survival. Guest-write wait at 2 s loads faster (GAIN: load, weak). All three arms show a refusal lead. Nothing else moved.** Nothing is adopted from D alone. By the rules, a lead goes to a 4-against-4 confirm batch.

## Setup

- Build T186W: eboot sha256 `f15d0b80…e66d`, lapy `821d4601…4199`. The version line read `01.219.028 (Nov 28 2026 13:36:42)` on every start.
- Store `prep_5093ab9e`, built on this console: 80,977 known, 0 left on every start.
- Amendment 5 every start: `user/cache` restored to the clean seed (store files, `prep_stores.txt` and the recipe; no `vulkan_*.bin`, no `first_start.list`). `cache/radv` was empty at every boot.
- Settings as `config-d.json`, checked on every start from the app's `launch:` lines.
- Route `field-to-past-field.txt` (sha1 `c4fada64155f`), 1,200 s cap. Each start was closed 6 minutes after the black, or after the route ended, whichever was later.
- Order as `ORDER.txt`: 24 starts, 12 controls and 4 per arm. One uncounted warm-up start ran before them.

## Two runner notes

1. **Test-boot lines.** The kit's envs carry no `EDEN_TEST_BOOT` or `EDEN_TEST_SCRIPT`, which the env hash leaves out. Without them the app stops at its launcher. The runner appended both lines to each start's `env.txt`. Every written env still hashes to its tag, and every `EDEN_ENV` echo matched its `env.txt`.
2. **Field save.** The first save tried (a field autosave on the dirt path) starts about a minute's walk from the route's first point. On D's cold boot, Link reached point 1 at about 203 s, so the 150 s STEER timed out at point 10 of 11, every time. That happened twice: the warm-up and a first C01. That try is not counted. A new save was made standing at point 1, and with it the route reached the gate on every start. Its caption and progress files are posted in the team channel.

## Per start (all 24 counted)

Numbers are from `tools/stk/stk_score.py` (stk_score 10). Refusals run to the script's end, "under 16 MiB" is seconds of the largest free block under 16 MiB, "worst" is the worst 5 s frame after the black, "load" is the gate load, and "fps" is the after-field window.

| # | Tag | Env hash | Store known / left | Echo | Result | Refusals | Under 16 MiB s | Worst s | Load s | fps |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C01 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 12 | 24.6 | 169.9 | 13.5 |
| 2 | G1 | f829956ad8f2 | 80977 / 0 | yes | completed | 0 | 16 | 38.3 | 143.6 | 13.0 |
| 3 | C02 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 26 | 27.7 | 150.7 | 12.8 |
| 4 | J1 | 2d86a3dd68eb | 80977 / 0 | yes | completed | 2 | 10 | 28.6 | 143.9 | 12.9 |
| 5 | C03 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 14 | 26.2 | 164.7 | 12.85 |
| 6 | T1 | 66151d9e44f2 | 80977 / 0 | yes | completed | 0 | 14 | 27.4 | 164.2 | 12.95 |
| 7 | C04 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 10 | 34.5 | 164.4 | 12.9 |
| 8 | J2 | 2d86a3dd68eb | 80977 / 0 | yes | completed | 0 | 12 | 27.6 | 142.4 | 12.85 |
| 9 | C05 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 16 | 28.6 | 169.3 | 13.0 |
| 10 | T2 | 66151d9e44f2 | 80977 / 0 | yes | completed | 3 | 6 | 31.0 | 142.8 | 12.85 |
| 11 | C06 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 16 | 22.3 | 145.9 | 12.7 |
| 12 | G2 | f829956ad8f2 | 80977 / 0 | yes | completed | 0 | 8 | 30.6 | 141.9 | 13.1 |
| 13 | C07 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 24 | 32.5 | 165.1 | 12.9 |
| 14 | T3 | 66151d9e44f2 | 80977 / 0 | yes | completed | 0 | 14 | 33.3 | 165.1 | 13.3 |
| 15 | C08 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 6 | 28.0 | 166.5 | 13.5 |
| 16 | G3 | f829956ad8f2 | 80977 / 0 | yes | completed | 0 | 22 | 28.2 | 135.1 | 12.8 |
| 17 | C09 | caa417bd540a | 80977 / 0 | yes | completed | 1 | 34 | 31.5 | 164.8 | 12.7 |
| 18 | J3 | 2d86a3dd68eb | 80977 / 0 | yes | completed | 0 | 34 | 32.5 | 165.0 | 12.7 |
| 19 | C10 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 8 | 24.5 | 166.2 | 13.8 |
| 20 | G4 | f829956ad8f2 | 80977 / 0 | yes | completed | 2 | 12 | 22.4 | 128.9 | 12.8 |
| 21 | C11 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 14 | 32.3 | 166.5 | 13.6 |
| 22 | T4 | 66151d9e44f2 | 80977 / 0 | yes | completed | 0 | 34 | 25.1 | 169.8 | 13.0 |
| 23 | C12 | caa417bd540a | 80977 / 0 | yes | completed | 0 | 10 | 25.3 | 165.4 | 12.9 |
| 24 | J4 | 2d86a3dd68eb | 80977 / 0 | yes | completed | 2 | 24 | 22.4 | 165.1 | 13.0 |

Every start reached the game, finished the route and closed normally. There were no crashes, no lost routes and no voids. In each arm start, the arm's own line was gone from the echo. The scorer marks the end of each start `tail_unverified` because the copy-back ends at the close. `script_done` is logged on every start.

## Calls per arm (4 against 12)

| Arm | Survival | Refusals | Under 16 MiB | Worst after black | Load | fps after field |
|---|---|---|---|---|---|---|
| Control (12) | 12/12 | mean 0.1 (0-1) | 15.8 (6-34) | 28.2 s (22.3-34.5) | 163.3 s (145.9-169.9) | 13.1 (12.7-13.8) |
| G, guest write 2 s (4) | 4/4, NO HARM SEEN | 0.5, **lead** | 14.5 | 29.9 s | **137.4 s, GAIN (weak)** | 12.9 |
| J, JIT commit 2 s (4) | 4/4, NO HARM SEEN | 1.0, **lead** | 20.0 | 27.8 s | 154.1 s, **lead** | 12.9 |
| T, no block trim (4) | 4/4, NO HARM SEEN | 0.8, **lead** | 17.0 | 29.2 s | 160.5 s | 13.0 |

- **G load GAIN:** every G load (128.9, 135.1, 141.9, 143.6 s) is below every control load (lowest 145.9 s). The chance of that with no effect is 1 in C(16,4) = 1 in 1,820, which counts as weak. The G starts are spread through the order (2nd, 12th, 16th, 20th), so run order doesn't explain it.
- **Refusal leads:** each arm's mean is more than 2 × sd × √(1/4 + 1/12) above the controls'. The counts are small (arms 0-3 per start, 11 of 12 controls at 0) and the controls' sd is near zero, so this test is generous here.
- **J load lead:** 9.2 s under the controls against a bar of 8.4 s.
- Under 16 MiB, worst after the black and fps after the field are SCREENED, NO HARM SEEN for all three arms.
- For G and J, read these as 10 s against 2 s, not as wait against no wait.

## Notes

- Gate loads fall into two groups on every arm: about 142 s and about 166 s. All four G starts landed in the fast group, and 10 of 12 controls in the slow one.
- On D's cold boot, the gate load takes about 2.5 minutes on this console, and the worst frame after it is 22-38 s.
- After block 1, G1 (38.3 s worst after the black) and J1 (2 refusals) looked like harm. Neither held over 24 starts.

## Next

A 4-against-4 confirm of G (guest write at 2 s) on load, with refusals recorded for all three arms. It can run on this console with the same seed and save.

## Review notes (GrowingBlackBeans, 1 Dec 2026)

Added at review, with waveydude's read unchanged above. All 24 starts were rescored with stk_score 10, and every number in the table matched. None of these notes changes a call.

- **The setup isn't D's control.** Every start ran T186W (version line `Nov 28 2026 13:36:42`; the alpha T186's is `Nov 14 2026 23:24:15`), with `EDEN_UP_W_HEAP_RESERVE_FIX=1` in every env, controls included. stderr shows it on (`EDEN_UP_W_HEAP_RESERVE_FIX on: ...`). That line is the only difference from the control env. So this batch reads T186W with the heap reserve fix, on 9.40, from the clean seed. The comparison inside the batch holds; it isn't the alpha T186 control.
- **The rules.** D's rules are Vampinity's [#2 comment of 26 Nov](https://github.com/Vampinity/GreenHatBoy/discussions/2#discussioncomment-19919764) and its [27 Nov amendment](https://github.com/Vampinity/GreenHatBoy/discussions/2#discussioncomment-19952002) (the env echo must match). `D-RULES`, `config-d.json`, `ORDER.txt` and amendment 5 (the clean-seed restore) aren't on GHB. The posted rules put the whole cache back from one copy, as in C; this batch used the clean seed instead. The scorer labels these starts `warm` (a prepared store was loaded); "cold" above means no driver caches.
- **G's gain is a split, not a shift.** Gate loads fall into two groups, about 142 s and about 166 s. All 4 G starts are in the fast group, against 2 of 12 controls, 2 of 4 J and 1 of 4 T. G's load also clears a two-sided permutation test (p 0.0005, the floor for 4 against 12). A confirm should count which group each start lands in, not only the mean.
- **J's wait never acted.** None of the 24 starts has the JIT wait line (`JIT code cache: no memory for its next part`), so J's load lead (permutation p 0.037) and refusal lead (p 0.05) are chance here. G's own waits can't be seen, because the fault log (`EDEN_UP_FAULT_LOG`) was off.
- **Next:** G's confirm moves to GrowingBlackBeans's console.
