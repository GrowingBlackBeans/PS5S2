# Changes from my own copy

These files were copied on 17 Nov 2026 from the tools folder I run my scripted starts with. Only the copies were
edited. Line numbers in the first part are those of the originals. Old values are not repeated here on purpose.

The rule for every change of 17 Nov: a value that belongs to one person or one home became a setting, read
through `runner_config.py` from `runner-config.json`.

## New files (17 Nov)

| File | What |
|---|---|
| `runner_config.py` | The settings reader, plus four small helpers the tools share: `notify`, `keep_awake`, `process_list`, `hwaccel` |
| `runner-config.example.json` | The settings file to copy and fill in |
| `README.md`, `CHANGES-FROM-ORIGINAL.md` | This documentation |

## auto-run.py (the runner), 17 Nov

| Original line | Was | Now |
|---|---|---|
| 90-91 | the app's id and data folder, fixed in the code | `app.id`, `app.data_dir`; the line before imports `runner_config` |
| 102-103 | the ShadowMount log path, and two app folders for `env.txt`, one of them a backup folder that exists only on my console | `app.shadowmount_log`, `app.env_folders` (default: the installed app's folder only) |
| 105 | the output folder, a fixed folder in my home | `folders.out_root` |
| 918 | the capture source's name in OBS | `capture.source` |
| 1041-1042, 1047 | old test videos moved to the macOS Trash | moved to `folders.video_trash`; with none set they stay where they are |
| 1190, 1195-1199 | a macOS notification (osascript) | `runner_config.notify` (`notify.command`: print only, macOS, or your own command) |
| 2538 | `--host` required on every call | `--host` optional when `console.host` is set; still no address in the code, and no address at all is an error (new check after line 2598) |
| 2548-2551 | web, ftp and OBS ports and the OBS host as fixed defaults | defaults from `console.web_port`, `console.ftp_port`, `capture.obs_host`, `capture.obs_port` |
| 2552 | `--no-frames` off by default | on by default when `capture.enabled` is false |
| 2598 (after) | | the address and ports this run was started with are handed on (`runner_config.use_console`), so the save put-back the runner starts talks to the **same console as the test**, also when `--host` differs from the settings |
| 2616-2617 | `caffeinate` (macOS) | `runner_config.keep_awake` (`keep_awake.command`: auto picks caffeinate or systemd-inhibit) |
| wording | my first name in help texts, comments and one variable name (11 lines) | "the owner"; the variable is `told_owner` |

## Small tools, 17 Nov

| File | Original line | Was | Now |
|---|---|---|---|
| `auto-run-wait.py` | | nothing private | no change on 17 Nov |
| `restore-save.py` | 5-8, 18-19 | console address, ports, the save folder with my profile folder, the app id | `console.*` (or the address the runner handed on), `game.save_dir`, `app.id`, `app.data_dir` |
| `backup-save.py` | 2-6, 23 | console address, the save folder with the profile folder, a backup folder in my home | `console.*`, `game.save_dir`, `folders.save_backups` |
| `set-env.py` | 8-12 | console address, the two app folders | `console.*`, `app.env_folders` |
| `obs-fit.py` | 8-9, 12 | OBS address, port and source name | `capture.*` |
| `GUIDE.md` | whole file | the console address (3 places), my folders (2), my first name (1), a save name (1), macOS wording (2) | placeholders and setting names; a short note at the top; the credit line to heydemoura is kept |
| `lint-scripts.py`, `video-check.py` | | | copied without any change |

## The cold option, 18 Nov

New code, not in my own copy. Line numbers are this folder's.

| File | What |
|---|---|
| `cold_caches.py` | **New.** Sets the shader store and the driver cache aside (renames only) and puts them back, the start-up check, the boot-log cold proof. Since the evening of 18 Nov it keeps the shader set's recipe (`*.nx2recipe`) and `shader_set_index.txt` in place by default: it makes the empty live title folder (`allowed_folder`) and renames those two kinds of file between it and the `.cold-aside-` folder (`allowed_pair`, `keep_set`, `return_set`). `EDEN_TEST_COLD_SET=1` moves the set aside too |
| `auto-run.py` | imports `cold_caches`; `EDEN_TEST_COLD` and `EDEN_TEST_COLD_SET` checked in the plan and kept out of `env.txt` (`_SET=1` without a cold start is refused); `--cold`; `Console.rename_cold` and `Console.mkdir_cold` (their own allow-lists, `writable()` unchanged); `Batch.cold_recover` in `prepare`, `cold_aside` before `start`, `cold_back` after `finish_run` and in `run_test`'s `finally`; the cold proof in `close_run`; cold lines in `summary.md` (with the set files kept); `--restore-env --go` also puts back cold-start folders; a `cold_not_back` stop; a host check in `blocked` |
| `tests/test_cold_start.py` | **New** (as `cold_desk_test.py`, 24 cases, a local folder as the console) |

## The caches line and the offline guard, 21 Nov

| File | What |
|---|---|
| `cold_caches.py` | `boot_caches`, `boot_text`, `cache_line`, `cache_short`: what the boot log says about a start's caches (the store's name, new or reused, its pipeline count and build number, pipelines known and left to prepare, records read, Total Pipeline Count, whether a driver pipeline cache loaded) and the one line made from it. The store line is read with the pattern of `tools/stk/stk_score.py`; "reads as" cold, warm or half follows the run contract |
| `auto-run.py` | `Batch.cache_report`, called from `close_run` for every start that was launched: the line goes to `batch.log`, `result.json` (`caches`), `summary.md` ("Caches per start") and, for a cold start, `cold.log`. A start whose boot log does not read as asked gets a note. No verdict changes: `cold.proof` is as it was |
| `tests/offline_guard.py` | **New.** Makes every socket connect, name lookup and child process fail inside the test process, and keeps a list of what was tried |
| `tests/test_cold_start.py` | moved into `tests/`, runs under `unittest`; the guard is put in before the runner loads and every case checks that nothing was tried; the stand-in console's address is a name that cannot resolve; every folder setting points into the scratch folder; the stub start writes boot lines in the app's real wording; 7 new cases (22 to 28): the warm line, the cold line, a log that does not read as asked, a log without a store line, the guard against the real console class, a plan print that makes no console, and a fault in the reader that costs a start nothing |
| `README.md` | rewritten for this folder: a warm start, a cold start, the caches line, what it needs on the console, what is not proven |
| `GUIDE.md` | the two first-run plans are written out (the `first-run/` folder is not here); the videos' folder is the setting; "What it will never do" names the cold renames and the save tool; the part on how my own copy was tested is cut to what applies here; two game names taken out |
| `.gitignore` | **New.** Keeps `runner-config.json` out of git |
| wording | `auto-run.py`, `auto-run-wait.py`, `backup-save.py`, `restore-save.py`, `lint-scripts.py`: comments that named a folder or script of my own set-up, the game or its main character now say it in general words. `restore-save.py`'s first lines now say plainly that it removes save slots. No code line changed in these five places |

## The whole-cache restore, 23 Nov

New code, not in my own copy: our night kit's restore tool of 22 Nov, ported into this runner's style.
GrowingBlackBeans asked for it on PR #38 (his `warm-run-steps.md`, step 0).

| File | What |
|---|---|
| `warm_cache.py` | **New.** The copy (`make_copy`, `check_copy`: manifest, `SHA256SUMS`, `copy.json`), the owner's two folders renamed aside and proven unchanged (`set_aside`, `owner_intact`), the restore before every start (`restore`: delete the live folders, upload the copy, list, read back), the way back (`back`) and the start-up check (`recover`). Its own write rules: `write_ok`, `delete_ok`, `rename_ok` |
| `auto-run.py` | imports `warm_cache`; `--warm-copy`, `--make-warm-copy`, `--check-warm-copy`; `Console.download` and `Console.warm_writer`, with a `WarmWriter` that checks the rules again before each FTP write (`writable()` unchanged); `Batch.warm_recover` in `prepare`, `warm_aside` at its end, `warm_restore` before every start, `warm_back` in `run`'s `finally`; `warm_restore` in `result.json`; the caches line of a restored start; a "Whole-cache restore" part in `summary.md`; `--restore-env --go` also puts the owner's folders back; two stops (`warm_failed`, `warm_not_back`); a host check in `blocked`; a cold start with `--warm-copy` is refused |
| `tests/test_cold_start.py` | a fake FTP session for the restore's writes, and 13 new cases (29 to 41) |
| `README.md`, `GUIDE.md` | the warm control section, what it writes on the console, the tests |

## No deletes, and a ProsperoMgr launcher, 23 Nov (evening)

Asked for by GrowingBlackBeans on PR #38: websrv's `fs?fmt=json` listing follows links (`src/fs.c`: `fstatat`
without `AT_SYMLINK_NOFOLLOW`), so a delete that walks it could go through a link; and his console starts titles
with ProsperoMgr, not websrv's `/launch`.

| File | What |
|---|---|
| `warm_cache.py` | `remove_tree` and `delete_ok` are gone. A live folder that must make way (before every restore, and at the batch end) is renamed aside whole with one rename to `<folder>.old-<YYYYMMDD-HHMMSS>[-n]` (`set_old`), noted in `warm-note.json` ("old") before the rename, and kept. `rename_ok` allows that one more rename (`old_ok`: a live folder to its own `.old-` name, one way, strict pattern); `write_ok` refuses anything under an `.old-` name. A rename that cannot be done stops the step with `COULD NOT RENAME ... ASIDE`. `old_folders` lists every `.old-` folder on the console at the batch end for `summary.md` (reads only). The walk stays, for reads only |
| `auto-run.py` | `WarmWriter.dele` and `WarmWriter.rmd` are gone (the restore can no longer send `DELE` or `RMD`). The plan print says how many test caches a plan leaves on the console; `summary.md` lists every `.old-` folder. New `--launcher websrv|prosperomgr`, `--launcher-host`, `--launcher-port`, `--check-launcher`: `Batch.launch` makes one ProsperoMgr launch call (no websrv retry) and stops the start as "did not start" on a refusal; `launcher_check_command` reads the running title and temperatures |
| `launchers.py` | **New.** ProsperoMgr's `GET /api/titles/running`, `POST /api/titles/launch` and `GET /api/thermal`, read from its public source (notmaj0r/ProsperoMgr commit 231363b; the same in release v1.2.1). Starts nothing while any big app runs; a notification-only launch or an error is a refusal |
| `runner_config.py`, `runner-config.example.json` | a `launcher` setting: `kind`, `host` (empty: the console's), `port` (7070) |
| `restore-save.py` | slots not in the backup are no longer deleted file by file from a listing: each is moved with one rename to `<data_dir>/old-save-slots/<title>-<time>-<slot>` (the folder made once, outside the emulator's save tree), and named in the last line |
| `tests/test_no_delete.py` | **New**, 7 cases (N1 to N7): links inside a test cache, the live folder itself a link, a refused rename, the plan print, a save slot that is a link, the ProsperoMgr calls, `--check-launcher` |
| `tests/test_cold_start.py` | the stand-in lists like websrv (links followed, a dangling link left out); its FTP session keeps `DELE`/`RMD` as the server does them so a case could show an old delete, and every case now checks that none is sent; cases 29, 36 and 38 follow the renames |
| `README.md`, `GUIDE.md` | why renames and not deletes, the `.old-` folders and the room they take, the launcher and what it does not change (reads still go through websrv) |

## Not in this folder

My queue (several plans in a row), my result tool, its flash meter, the tool that cuts a `LOOK` check from a
screenshot, and two data files they read. The cold option also changed two lines of the queue and three of the
result tool; those changes are not here either. The runner still names the result tool in a few comments, and
loads it only for a plan with `live`, which this folder does not support.

## Checked

- 17 Nov: syntax check of every file; with a scratch settings file the wrapper and the runner load and print
  a plan without `--go`.
- 21 Nov: the offline tests, 31 of 31, on Python 3.11 and 3.15 (macOS). Broken on purpose in scratch copies, the
  tests fail as they should: without the stand-in console (the guard stops and lists every try), with the store
  always read as reused, without the caches line, without keeping the shader set, and with a keep rule that
  takes every file.
- 21 Nov: the reader of the boot log against ten packed starts in `runs/` (read as text, nothing run from
  them): from GrowingBlackBeans two cold controls and two half-warm starts of 17 Nov, his store build and two
  warm starts of 18 Nov, and one start of 12 Nov on an older build; from me two first starts of 15 Nov. Nine
  read as their author classed them, and his warm control gave his own numbers (80770 reused, 80770 known,
  0 left, 3 own records, Total Pipeline Count 4). The older build has no store line: its store fields and its class
  come out empty with the reason, as they should.

- 23 Nov: the offline tests, 44 of 44, on Python 3.11 and 3.15 (macOS). Broken on purpose in scratch copies of
  `warm_cache.py`, the tests fail as they should: without the check of the owner's folders before a delete,
  without the read-back compare, without the SHA-256 compare of the copy, without the listing check after an
  upload, without the check of an aside folder before it is renamed back, without the refusal of an aside
  folder this computer has no note of, without the hash of each file right before its upload, without the
  refusal of unreadable logs in the closed check, and without the aside check before a new copy (9 of 9).

- 23 Nov (evening): the offline tests, 51 of 51 (44 + 7), on Python 3.11 and 3.15 (macOS); `lint-scripts.py`
  flags nothing. The new link cases run against the 31ace18 `warm_cache.py` and `restore-save.py` in a scratch copy
  fail as they should: the files behind the links are deleted there (N1, N2, N5), and a refused rename does not
  stop it (N3).

Not checked: any contact with a console, OBS, a save put-back, ProsperoMgr, and Linux.

## 27 Nov 2026 (GrowingBlackBeans): stop when the app didn't take the start's env.txt
`auto-run.py`. After a start finishes, if the app did not report every
env.txt line the runner wrote (`EDEN_ENV <line>` in heap.log, the same check as the "env.txt lines the app did not
report" note), the batch stops with the new ending `env_not_taken`; the start's files are kept and the next `--go` waits
for `--new-boot` or `--clear-stop`. Why: in batch L7's second sitting (26 Nov) all 23 starts took the env.txt that was
in the app folder before the batch, after a freeze the night before, and only a note said so. All 44 offline cases in
`tests/test_cold_start.py` pass (Python 3.12); checked against a bad start (L7 Y2: stops) and two good ones (go on).

## 27 Nov 2026 (GrowingBlackBeans): stop at a start in the FAST state
`auto-run.py`. After a start finishes and its env check passes, the
runner reads the field's work a frame from the start's own eden_log.txt (median ring k words of the 5 s windows from
90 to 140 s, through `eglog.py`) and stops with the new ending `fast_state` below 110k: the same rule as
`automation/state-check.py`. Why: 14 starts of L7's redo (27 Nov, 00:17-02:14) ran at ~81k words and ~28 fps against
124-154k in every other start, and nothing said so until the desk. A start with no field windows (a crash before
90 s) is not judged. `eglog.py` must be beside `auto-run.py`: without it the first start refuses before anything
moves (ending `tool_error`). All 44 offline cases pass (Python 3.12, with `eglog.py` beside it); checked against two
FAST redo starts (C3, C9: stop) and two normal ones (C10, Z1: go on).

## 2 Dec 2026 (GrowingBlackBeans): stop when the app is mounted from another folder
`auto-run.py`. At start-up and right before each `/launch`, the runner
reads ShadowMount's log and takes its newest `nullfs mounted: <folder> -> /system_ex/app/PPSA98515` line. If `<folder>`
isn't one of `app.env_folders`, the batch stops with the new ending `app_elsewhere` before the app starts (env.txt goes
back as for any stop). Why: with a USB drive in the console that holds a `PPSA98515/` copy, ShadowMount mounts that copy
as the app ("Duplicate PPSA98515 ignored: /data/homebrew/PPSA98515, existing: /mnt/usb1/PPSA98515"), and the app reads
the copy's env.txt from /app0. L4P's start 1 (2 Dec) ran 8 minutes on it before `env_not_taken` caught it. The two
play sessions of 30 Nov and 2 Dec ran on it too, and their saves went to the discard copy. Checked on L4P start 1's
log: whole, it stops (`/mnt/usb1/PPSA98515`); cut before the drive's 09:01 mount, it goes on (`/data/homebrew/PPSA98515`).
No mount line, a trailing slash or CRLF, and another title's mount all go on. All 44 offline cases pass (Python 3.12).
Not checked on a console yet.

## 5 Dec 2026 (GrowingBlackBeans): save the live caches as a copy after a test (save_copy)
`auto-run.py` and `warm_cache.py`. A plan entry may carry `"save_copy": "<name>"`: once the app has closed
after that test and its checks have passed, both live cache folders are copied whole into a new copy of that name beside
`--warm-copy`'s (`warm_cache.make_copy`: listed before and after, SHA-256 list, `copy.json` naming the batch, the test
and its ending), before the next save goes back and before anything else moves. A later test of the same plan may
restore from it with `warm_copy`. Why: lane 5 builds a shader store per arm. Inside a whole-cache batch the store a set
start builds lives only in the test caches, and the batch end puts the owner's caches back over it, so `--make-warm-copy`
afterwards copied the wrong thing. With `save_copy` one unattended plan can do a set start from a recipe seed (saved), a
second set start from that copy (saved), and a proof start on the finished copy, for each arm.
- Refused before anything moves: without `--warm-copy`; a bad name; a test that restores from a copy before the test that
  saves it; two tests saving the same name; a test saving over the copy it restores from; a copy of that name already
  there (never written over).
- Copies a plan saves are checked when a test restores from them, not at the batch start.
- If the save fails, the batch stops with the new ending `save_copy_failed` before the next start; the owner's caches go
  back as for any stop.
- `make_copy(..., test_cache=True)`: inside a batch the owner's folders are aside on purpose, so the leftover check that
  `--make-warm-copy` makes (a test cache left live) is skipped for this call only.
- The plan print lists each save. All 51 offline cases pass (Python 3.14, in the build container): 49 (built, saved,
  built on, saved again, proof start on it; the owner's back), 50 (the refusals), 51 (a save that fails stops the batch
  before the next start). Not checked on a console yet.

## 5 Dec 2026 (GrowingBlackBeans): the FAST check skips shader set starts
`Batch.fast_state` returns nothing for a test whose env has `EDEN_UP_SHADER_SET_PREPASS=1`. A set start runs its pass
before the game and ends at the title, so its 90-140 s windows (when the store is already complete) are the title's and
would read as the FAST state, stopping lane 5's build plan. Every other start is read as before. Offline case 52;
52 of 52 pass in the eps5-build container.

## 3 Dec 2026 (GrowingBlackBeans): a test's own whole-cache copy (warm_copy)
`auto-run.py`. A plan entry may carry `"warm_copy": "<name>"`: that test restores from the copy of that name beside
`--warm-copy`'s instead of `--warm-copy`'s own. Why: lane 5 runs each mix on a shader store of its own in the same
sitting as controls on the shared copy (taking out a line in the store's name needs a store of its own). Every copy the
plan names is checked before anything moves; the plan print lists the tests with their own copy. Offline case 45.

## 3 Dec 2026 (GrowingBlackBeans): --freeze-wait
`auto-run.py`. The guest thread's wait for the GPU thread that stops the batch as a freeze becomes a setting
(`--freeze-wait`, default 30 s, as before). Why: batch DG's clean-seed load stalls 20-30 s and is not a freeze.

## 4 Dec 2026 (GrowingBlackBeans): a test's own freeze limit (freeze_wait)
`auto-run.py`. A plan entry may carry `"freeze_wait": <s>` (30 to 600) in place of `--freeze-wait`'s. Why: DG's
clean-seed controls (90 s) and I1's warm starts (30 s) shared one sitting. Offline case 48.

## 5 Dec 2026 (GrowingBlackBeans): where eglog.py is found
`auto-run.py`. The FAST check's `eglog.py` is taken from beside `auto-run.py` as before, else from its place in the
GreenHatBoy tree (`tools/GrowingBlackBeans/eglog/eglog.py`), so a checkout of the repository runs without a copy.

## 5 Dec 2026 (GrowingBlackBeans): the FAST check is opt-in (review of #86)
`auto-run.py`. The FAST state check reads a start only when its plan entry asks for it (`"fast_check": true`): its
110k line fits the warm field route, not every test. `eglog.py` is needed only then. A plan in which some test asks
and no `eglog.py` is found (beside `auto-run.py` or in the GreenHatBoy tree) is refused before anything is sent. A plan
that doesn't ask runs without it, and the plan print says how many tests ask. `fast_check` must be true or false.
A shader set start is still skipped even when it asks. Offline case 53 (and 52, updated); 53 of 53 pass.
