# A control start under the run contract (from 16 Nov 2026)

Replaces `sessions/2026-11-16/findings/runAC-CONSOLE-STEPS.md` for every control start after runAC5. What changes: the game boots by
itself (no launcher), the app is closed with `test-quit` (not Touchpad + L1), and what comes back is one
flat folder holding this run's files only. The scorer (`gbb-tools/stk/`) checks every one of these from
the log afterwards, so a step that slips is caught, not trusted.

The env for a control start is `env-control/env.txt`: the alpha's own env, `EDEN_GUEST_SWAP_AHEAD_MIB=2048`
for 13.x, `EDEN_TEST_DISCARD_SAVE=1`, `EDEN_TEST_BOOT=0400486024DEC000` (the game's id), and the script line.
The scorer reads it as `stock_alpha_v40_13x`: one line from the alpha.

## Once

- [ ] `env-control/env.txt` over the app folder's `PPSA98515/env.txt`.
- [ ] The route script in `/data/eglantineps5/`.
- [ ] No `/data/eglantineps5/config/env.txt` (Testing switches), or it is set aside.
- [ ] Your save is on the console (the route needs the overwrite question; it writes only to a copy).

## Before each start (app closed)

**The app must be fully closed, not just back at the launcher.** It writes its pipeline cache when
the game stops and when the app closes, and re-creates `user/cache` to do it — that is how runAC2, AC4
and AC5 came back half warm. After the last start's `test-quit` it is closed; otherwise close it from
the PS5 home screen first, then rename.


1. Rename `/data/eglantineps5/user/cache` and `/data/eglantineps5/cache` to `cache.after-<previous run>`.
   Check `user/` has no plain `cache` left — **check again right before launching.**
2. Rename `/data/eglantineps5/logs` to `logs.before-<this run>`. The app makes a new one.
3. **Create an empty file `/data/eglantineps5/test-boot-once`.** Without it the game does not boot itself:
   the app removes the file at each start, so it has to be put back for every start.
4. Check Handheld and 1x once in the app if anything changed. Skip any update.

## The start

5. Open the app and **don't press anything**. The game boots by itself and the script plays.
   If the launcher just sits there, the file from step 3 is missing, or the game isn't where the app
   searches (`roms/` in the game files folder) — the launcher says which.
6. **Any time from about 70 seconds after the door opens, create an empty file
   `/data/eglantineps5/test-quit`.** The script ends 60 s after the door (the village fly-over, then a
   30 s stand); **before that, the app quits mid-route and the run is invalid**, so leave a margin. After
   it there is no limit: how late the app closes is recorded but changes no number (decided 16 Nov,
   after runCC1–CC3). Counting from the moment the door opens is the easiest clock.

**Baseline route: the house door (17 Nov).** On the control, 1 start in 10 has missed the house door here (with swap-ahead at 12288, 3 of 3 did). In
`stderr.log`, `wait_skipped line=114` then `wait_timeout line=117` means it has: the start is lost, so quit and
relaunch rather than wait. 17 Nov: BD1 missed it too (2 of 12 on 2048). The fix is route v9 (the camera swing removed, `runBW1`–`BW4`; v8, the picture check, failed in runBX1); in v9 the same signal is `wait_skipped line=115` then `wait_timeout line=118`.

## After

7. Into the run folder, flat, no subfolder:
   - `/data/eglantineps5/user/log/eden_log.txt`
   - everything in the new `/data/eglantineps5/logs/`: `stderr.log`, `heap.log`, `boot-trace.txt`, and a
     `crash-*` set if it crashed.
8. The run folder already holds `env.txt`, `script.txt` and `declared.json`. I score it with
   `stk_score.py`; the row says `control_eligible: true` when every check passed.

**Still to come:** `stk check` (waveydude's stamp guard) before step 5, once he sends `stamp_guard.py`.
