#!/usr/bin/env python3
"""wayback.py (PS5 tools chat, 3 Dec 2026; reviewed and hardened the same day). A reusable, desk-tested way-back
helper for kits, written after a network drop on 3 Dec 05:30: when a run ends `no_answer`, the console is off the
network and the kit's env/config put-back can't run. This module waits for the console to come back (stably), confirms
the app is really closed by the runner's OWN tests, finishes any pending restore (env/config, and caches set aside by a
cold start or a whole-cache restore) through the sanctioned path, and checks the config is as it was at begin.

A kit IMPORTS it (no edits to Ocarina's kits):
    import wayback
    r = wayback.wayback(wayback.Plan(host=HOST, out_root=DIR, runner="auto-run.py", begin_config_sha=SHA))
    if not r["ok"]: ...   # r["result"] says why; r["latch_set"] is always present
Or run it: `python3 -I wayback.py --host H --out-root DIR [--runner auto-run.py] [--begin-config-sha HEX]
[--timeout 600] [--ports 8080,2121,...] [--dry]`. A relative `runner` resolves to the in-repo runner folder
(../runner/ next to this tool's folder) when it is there, else beside wayback.py; pass an absolute path to run a
runner elsewhere.

What it does, in order (local checks FIRST so latch/pending are always reported, even with the console down):
  1. Read the runner state file `auto-run-state.json`. Missing (wrong --out-root: a real batch always saves it),
     out_root not a directory, unreadable, not JSON, or not a dict => STOP ("needs a look"). Report the stop latch
     (`stopped`) and anything pending: `pending_restore` (env/config), `warm_pending` (the owner's caches set aside by
     a whole-cache restore) and `cold_pending` (caches set aside by a cold start). The runner's
     `--restore-env --go` puts all three back.
     Any pending entry for a DIFFERENT host => STOP (never probe/write against the wrong console).
  2. Refuse while the runner holds `.auto-run.lock` (a non-blocking flock probe; the file is not created/truncated).
  3. Wait (up to --timeout) for the console to be STABLY up: ping AND all side-effect-free payload ports answer for
     `stable_samples` consecutive probes (websrv 8080, FTP 2121, Payload Manager 8084, nowplaying 8765, Garlic 8082;
     --ports sets another list, e.g. --ports 8080,2121,8765 to skip Payload Manager and Garlic). The list must hold
     websrv (8080) and nowplaying (8765): step 4 needs both, so a list without them is refused UP FRONT, right after
     the local state read and before any probe (a console with only websrv and ftpsrv can never pass the way back;
     it says so at once instead of waiting out the timeout and then reading as "app may be open").
  4. Confirm the app is CLOSED using the runner's/kits' own checks, not nowplaying alone (app_closed.py, auto-run.py
     mounted_sandboxes/other_games): eden_log.txt steady over `settle` s, NO PPSA98515 sandbox with a `data` mount
     (minus the state's stale_sandboxes), NO other-game sandbox, and nowplaying `running` not True. ANY unknown => NOT
     closed, STOP (never restore under a possibly-live app).
  5. If anything is pending for THIS host and not --dry, re-check the lock, then run
     `auto-run.py --restore-env --host H --out-root DIR --go` (the sanctioned path; it takes only_one_run and checks
     the put-back itself). Catch every subprocess error/timeout. Afterwards re-read the state to confirm
     pending_restore, warm_pending AND cold_pending are all gone and the latch did not change.
  6. Check the live config/eglantineps5.json sha256 against --begin-config-sha, read-only. None = not asked (OK);
     given-but-not-64-hex = 'bad-begin'; given-and-valid but the read failed = 'unread'; else match/differ. Only
     'match' and 'no-begin' are OK.
  7. Just before the verdict, re-read the state and re-probe the lock once more, so a stop latch or a runner that
     appeared during the steps above blocks a clean "way back OK".

HARD RULE: it NEVER writes the stop latch (`stopped`). It only READS it and always reports `latch_set`; a set latch
makes the result NOT ok. Clearing the latch stays a human step. It never launches the app, never writes the console
except through `auto-run.py --restore-env`, and never clears HOLD-PS5 (it reads HOLD-PS5 read-only and reports it).

Desk: pass a fake backend (Plan.backend) for behaviour; desk/wayback-desk.py also drives RealBackend's file reader,
lock probe, restore subprocess and /fs fetch against scratch files + a loopback server, and asserts the state filename
and CONFIG path match auto-run.py. No console, no network in the test."""
import argparse, contextlib, fcntl, hashlib, json, math, os, platform, re, socket, subprocess, sys, time
import urllib.parse, urllib.request

PAYLOAD_PORTS = {"websrv": 8080, "ftp": 2121, "pldmgr": 8084, "nowplaying": 8765, "garlic": 8082}
APP_CHECK_PORTS = ("websrv", "nowplaying")             # app_state needs both; a port list without them is refused
RUNNER = "auto-run.py"                                   # the runner's file name (in-repo: ../runner/)
PENDING_KEYS = ("pending_restore", "warm_pending", "cold_pending")   # auto-run.py restore_command puts all three back
STATE_FILE = "auto-run-state.json"                       # auto-run.py load_state/save_state
LOCK_FILE = ".auto-run.lock"                             # auto-run.py only_one_run
CONFIG_PATH = "/data/eglantineps5/config/eglantineps5.json"   # auto-run.py CONFIG (DATA + "/config/...")
EDEN_LOG_DIR = "/data/eglantineps5/user/log"             # auto-run.py EDEN_DIR
APP = "PPSA98515"                                        # auto-run.py APP
OTHER_GAME = re.compile(r"(PPSA|CUSA)\d{5}_\d{3}")       # app_closed.py / auto-run.py other_games
HOLD_FILE = "overnight/HOLD-PS5"                         # read-only report (after-boot-check.py style)


class StateError(Exception):
    """The runner state file exists but cannot be trusted (unreadable, corrupt, or not a dict)."""


def _finite(name, value):
    """A non-negative, finite float -- refuses nan/inf/negative (an inf/nan timeout would loop forever)."""
    v = float(value)
    if not math.isfinite(v) or v < 0:
        raise ValueError(f"{name} must be a finite, non-negative number (got {value!r})")
    return v


def resolve_runner(runner, here=None):
    """Absolute runner path. An absolute `runner` is used as is. A relative one is looked for in the in-repo runner
    folder (<here>/../runner/<runner>) first, then beside wayback.py (<here>/<runner>); if neither exists, the in-repo
    path is returned (the restore then fails with a non-zero rc, safely)."""
    if os.path.isabs(runner):
        return runner
    here = here or os.path.dirname(os.path.abspath(__file__))
    in_repo = os.path.normpath(os.path.join(here, "..", "runner", runner))
    beside = os.path.join(here, runner)
    if os.path.exists(in_repo):
        return in_repo
    if os.path.exists(beside):
        return beside
    return in_repo


def ping_argv(host, system=None):
    """ping one packet with a 2 s wait. The wait flag differs: on Linux -t is the TTL, so the timeout is -W; on macOS
    (and the BSDs) -t is the timeout in seconds. The count flag (-c 1) is the same on both."""
    wait = ["-W", "2"] if (system or platform.system()) == "Linux" else ["-t", "2"]
    return ["ping", "-c", "1", *wait, host]


def parse_ports(text):
    """--ports '8080,2121' -> {'websrv': 8080, 'ftp': 2121}. Known ports keep their PAYLOAD_PORTS name (app_state and
    the config check look up websrv/nowplaying by name); any other port is named 'port<N>'."""
    names = {p: n for n, p in PAYLOAD_PORTS.items()}
    out = {}
    for part in text.split(","):
        part = part.strip()
        try:
            port = int(part)
        except ValueError:
            raise argparse.ArgumentTypeError(f"--ports wants comma-separated port numbers, got {part!r}")
        if not 1 <= port <= 65535:
            raise argparse.ArgumentTypeError(f"--ports: {port} is not a port number")
        out[names.get(port, f"port{port}")] = port
    if not out:
        raise argparse.ArgumentTypeError("--ports is empty")
    return out


class Plan:
    def __init__(self, host, out_root, runner=RUNNER, begin_config_sha=None, timeout=600, step=5,
                 stable_samples=2, settle=20.0, ports=None, backend=None, go=True):
        self.host = host
        self.out_root = out_root
        self.runner = runner
        self.begin_config_sha = begin_config_sha
        self.timeout = _finite("timeout", timeout)
        self.step = _finite("step", step)
        self.settle = _finite("settle", settle)
        self.stable_samples = int(stable_samples)
        if self.stable_samples < 1:
            raise ValueError("stable_samples must be at least 1")
        self.ports = dict(ports or PAYLOAD_PORTS)
        self.backend = backend or RealBackend()
        self.go = go


class RealBackend:
    """Mac-side reality. Every method is read-only except run_restore_env, which shells auto-run.py --restore-env."""

    RESTORE_TIMEOUT = 300

    # --- network, read-only -------------------------------------------------
    def ping(self, host):
        try:
            return subprocess.run(ping_argv(host), capture_output=True, timeout=10).returncode == 0
        except Exception:
            return False

    def port_open(self, host, port):
        try:
            with socket.create_connection((host, port), timeout=3):
                return True
        except OSError:
            return False

    def http_json(self, host, port, path):
        try:
            r = urllib.request.urlopen(f"http://{host}:{port}{path}", timeout=4)
            return json.loads(r.read())
        except Exception:
            return None

    def list_dir(self, host, port, path):
        """{name: entry} of a console folder over websrv /fs ?fmt=json (auto-run.py:779). Raises on any error."""
        url = f"http://{host}:{port}/fs" + urllib.parse.quote(path) + "?fmt=json"
        with urllib.request.urlopen(url, timeout=15) as r:
            if r.status != 200:
                raise RuntimeError(f"HTTP {r.status} for {path}")
            return {e["name"]: e for e in json.load(r)}

    def eden_log_size(self, host, port):
        s = [e.get("size") for n, e in self.list_dir(host, port, EDEN_LOG_DIR).items() if n == "eden_log.txt"]
        if len(s) != 1 or not isinstance(s[0], int):
            raise RuntimeError("eden_log.txt not listed with a size")
        return s[0]

    def app_state(self, host, ports, stale, settle):
        """(closed, detail). closed ONLY when every one of the runner's/kits' own closed-signals agrees; any unknown
        makes it NOT closed (a raise here is caught by wayback() as 'app state unknown'). Mirrors app_closed.py (eden
        steady), auto-run.py mounted_sandboxes (a PPSA98515 sandbox with a 'data' mount, keyed name@mtime, minus the
        state's stale_sandboxes) and other_games, plus nowplaying must say running:false with no title_id."""
        web = ports.get("websrv", 8080)
        a = self.eden_log_size(host, web)
        time.sleep(settle)
        b = self.eden_log_size(host, web)
        sandboxes = self.list_dir(host, web, "/mnt/sandbox")
        stale_set = set(stale or [])
        own = []
        for name, entry in sandboxes.items():
            if name.startswith(APP):
                inner = self.list_dir(host, web, "/mnt/sandbox/" + name)   # NO suppress: the app's own sandbox must
                if "data" in inner:                                        # be known, or the whole thing is unknown
                    key = f"{name}@{entry.get('mtime')}"                   # (auto-run mounted_sandboxes keys name@mtime)
                    if key not in stale_set:
                        own.append(key)
        others = []
        for name in sandboxes:
            if OTHER_GAME.fullmatch(name) and not name.startswith(APP):
                inner = {}
                with contextlib.suppress(Exception):                        # other games: as app_closed.py, a folder
                    inner = self.list_dir(host, web, "/mnt/sandbox/" + name)  # it cannot list counts as empty
                if len(inner) > 1:
                    others.append(name)
        now = None
        for _ in range(3):                                                  # nowplaying is required, not optional
            now = self.http_json(host, ports.get("nowplaying", 8765), "/now")
            if isinstance(now, dict):
                break
            time.sleep(0.5)
        np_running = now.get("running") if isinstance(now, dict) else "no answer"
        np_title = now.get("title_id") if isinstance(now, dict) else None
        np_closed = (np_running is False) and not np_title                  # fail closed on a silent/odd nowplaying
        closed = (a == b) and not own and not others and np_closed
        return closed, {"eden_steady": a == b, "eden_bytes": [a, b], "own_app_sandboxes": own or "none",
                        "other_games": others or "none", "nowplaying_running": np_running,
                        "nowplaying_title_id": np_title}

    def config_sha(self, host, port):
        """sha256 of config/eglantineps5.json over websrv /fs raw bytes (auto-run.py:766). None if it can't be read."""
        try:
            b = urllib.request.urlopen(
                f"http://{host}:{port}/fs" + urllib.parse.quote(CONFIG_PATH), timeout=8).read()
            return hashlib.sha256(b).hexdigest()
        except Exception:
            return None

    # --- local, read-only ---------------------------------------------------
    def read_state(self, out_root):
        """The runner state, strict. Unlike auto-run.py's load_state (which returns {} when the file is absent, for a
        fresh console), wayback runs only AFTER a batch, and a real batch ALWAYS saves the state file -- so a MISSING
        file means a wrong --out-root, which must stop the way back, not read as 'nothing pending'. Any of: out_root
        not a directory, file missing, unreadable, not valid JSON, or not a dict => StateError (nothing goes on)."""
        if not os.path.isdir(out_root):
            raise StateError(f"out_root is not a directory: {out_root!r} (wrong --out-root?)")
        p = os.path.join(out_root, STATE_FILE)
        try:
            text = open(p).read()
        except FileNotFoundError:
            raise StateError(f"no {STATE_FILE} in {out_root} (wrong --out-root? a real batch always saves it)")
        except OSError as e:
            raise StateError(f"{STATE_FILE} cannot be read: {e}")
        try:
            data = json.loads(text)
        except ValueError as e:
            raise StateError(f"{STATE_FILE} is not valid JSON: {e}")
        if not isinstance(data, dict):
            raise StateError(f"{STATE_FILE} is not an object")
        return data

    def lock_held(self, out_root):
        """True if the runner holds .auto-run.lock now. Non-blocking flock probe on a READ-ONLY fd opened with
        os.open(O_RDONLY) -- it never creates or truncates the file; the probe lock is released at once. (flock works
        on a read-only fd on macOS/BSD.)"""
        p = os.path.join(out_root, LOCK_FILE)
        try:
            fd = os.open(p, os.O_RDONLY)
        except FileNotFoundError:
            return False       # no lock file -> the runner is not running
        except OSError:
            return True        # can't even open it -> treat as held (fail closed)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            fcntl.flock(fd, fcntl.LOCK_UN)
            return False
        except OSError:
            return True
        finally:
            os.close(fd)

    def hold_set(self, out_root):
        """Read-only: is there a HOLD-PS5 marker? Reported, never acted on."""
        return os.path.exists(os.path.join(out_root, HOLD_FILE)) or \
            os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), HOLD_FILE))

    # --- the one write, through the sanctioned tool -------------------------
    def run_restore_env(self, runner, host, out_root, go):
        prog = resolve_runner(runner)
        argv = [sys.executable, "-I", prog, "--restore-env", "--host", host, "--out-root", out_root]
        if go:
            argv.append("--go")
        r = subprocess.run(argv, capture_output=True, text=True, timeout=self.RESTORE_TIMEOUT)
        return r.returncode, (r.stdout + r.stderr)


def _norm_sha(s):
    if s is None:
        return None
    s = s.strip().lower()
    return s[7:] if s.startswith("sha256:") else s


_HEX64 = re.compile(r"[0-9a-f]{64}")


def wait_ready(plan):
    """(ok, detail). ok only when ping AND every payload port answer for stable_samples consecutive probes within the
    timeout. On timeout it says whether the console is down (no ping) or only payloads are missing."""
    b, t0, last, good = plan.backend, time.monotonic(), {}, 0
    while True:
        ping = b.ping(plan.host)
        ports = {name: b.port_open(plan.host, p) for name, p in plan.ports.items()}
        last = {"ping": ping, **ports}
        if ping and all(ports.values()):
            good += 1
            if good >= plan.stable_samples:
                return True, {"stable_samples": good, "last": last}
        else:
            good = 0
        if time.monotonic() - t0 >= plan.timeout:
            break
        time.sleep(plan.step)
    missing = [k for k, v in last.items() if not v]
    if not last:
        reason = "no probe ran (timeout too small)"
    elif not missing:
        reason = f"up but not stable ({good}/{plan.stable_samples} consecutive) before timeout"
    elif not last.get("ping", False):
        reason = "console down (no ping)"
    else:
        reason = "payloads missing"
    return False, {"timed_out_after_s": round(time.monotonic() - t0), "reason": reason,
                   "stable_run": good, "still_down": missing or ["(none: all up but unstable)"], "last": last}


def read_state(plan):
    """(state, pending, error). pending is {key: entry} for every set key of PENDING_KEYS ({} when nothing is
    pending). error is a message when the state cannot be trusted."""
    try:
        state = plan.backend.read_state(plan.out_root)
    except StateError as e:
        return None, None, str(e)
    pend = {}
    for key in PENDING_KEYS:
        entry = state.get(key)
        if entry is not None and not isinstance(entry, dict):
            return None, None, f"{key} is not an object"
        if entry:
            pend[key] = entry
    return state, pend, None


def wrong_host(pend, host):
    """The first pending entry that belongs to another console, as (key, its host), or None. auto-run.py's
    restore_command refuses each of the three for another --host, so the way back must not go on either."""
    for key, entry in pend.items():
        if entry.get("host") != host:
            return key, entry.get("host")
    return None


def latch_set(state):
    """read-only: is the runner's stop latch set? (We never clear it.)"""
    return bool((state or {}).get("stopped"))


def config_sha_check(plan):
    """(status, got). 'no-begin' (not asked) / 'bad-begin' (given but not a 64-hex sha) / 'unread' (given, live read
    failed) / 'match' / 'differ'. Only 'no-begin' and 'match' are OK. Read-only."""
    if plan.begin_config_sha is None:
        return "no-begin", None
    begin = _norm_sha(plan.begin_config_sha)
    if not begin or not _HEX64.fullmatch(begin):
        return "bad-begin", None         # empty/whitespace/non-64-hex: a check was asked for but can't be trusted
    got = plan.backend.config_sha(plan.host, plan.ports.get("websrv", 8080))
    if got is None:
        return "unread", None
    return ("match" if got == begin else "differ"), got


def wayback(plan):
    """Run the way-back. Returns a result dict; writes nothing except via auto-run.py --restore-env. Never writes the
    stop latch or HOLD-PS5. `ok` is True only on a clean way back; `latch_set` is always present."""
    out = {"host": plan.host, "ok": False, "latch_set": None, "steps": {}}
    out["hold_ps5"] = plan.backend.hold_set(plan.out_root) if hasattr(plan.backend, "hold_set") else None

    def report_state(state, key):
        out["latch_set"] = None if state is None else latch_set(state)
        out["hold_ps5"] = plan.backend.hold_set(plan.out_root) if hasattr(plan.backend, "hold_set") else None
        out["steps"][key] = {"ok": state is not None, "pending_restore": bool(state and state.get("pending_restore")),
                             "pending": [k for k in PENDING_KEYS if state and state.get(k)],
                             "latch_set": out["latch_set"], "hold_ps5": out["hold_ps5"]}

    def other_host(pend):
        wrong = wrong_host(pend, plan.host)
        if wrong:
            out["result"] = f"needs a look: {wrong[0]} belongs to {wrong[1]}, not {plan.host}"
        return wrong

    # 1. preliminary local state read (no network), so latch/pending are reported even if the console is down.
    state, pend, err = read_state(plan)
    if err:
        out["steps"]["state"] = {"ok": False, "error": err}
        out["result"] = f"needs a look: {err} (nothing done)"
        return out
    report_state(state, "state")
    if other_host(pend):
        return out

    # 1b. the app check (step 5) needs websrv and nowplaying. Refuse up front, before any probe, when the port list
    #     leaves one out: the app check stays strict (no nowplaying = never "closed"), but it should not look like a
    #     console problem after the full timeout.
    missing = [f"{n} ({PAYLOAD_PORTS[n]})" for n in APP_CHECK_PORTS if n not in plan.ports]
    if missing:
        out["steps"]["ports"] = {"ok": False, "missing": missing, "ports": plan.ports}
        out["result"] = (f"refused: the app check needs {' and '.join(missing)}; add it to --ports "
                         "(nothing probed, nothing done)")
        return out

    # 2. lock probe (local): never write while the runner is running.
    if plan.backend.lock_held(plan.out_root):
        out["steps"]["lock"] = {"held": True}
        out["result"] = "runner still running (.auto-run.lock held); nothing done"
        return out
    out["steps"]["lock"] = {"held": False}

    # 3. wait for the console to be stably back.
    ok, detail = wait_ready(plan)
    out["steps"]["wait_ready"] = {"ok": ok, **detail}
    if not ok:
        reason = detail.get("reason", "")
        out["result"] = ("console still down" if reason.startswith("console")
                         else "console not stable" if reason.startswith("up but not stable")
                         else "no probe ran (timeout too small)" if reason.startswith("no probe")
                         else "payloads missing")
        return out

    # 4. RE-READ the state (the runner may have changed it during the wait) and RE-PROBE the lock. From here on pending,
    #    the latch and stale_sandboxes come from this fresh read.
    state, pend, err = read_state(plan)
    if err:
        out["latch_set"] = None
        out["steps"]["state_after_wait"] = {"ok": False, "error": err}
        out["result"] = f"needs a look: {err} (nothing done)"
        return out
    report_state(state, "state_after_wait")
    if other_host(pend):
        return out
    if plan.backend.lock_held(plan.out_root):
        out["steps"]["lock_after_wait"] = {"held": True}
        out["result"] = "runner still running (.auto-run.lock held); nothing done"
        return out
    out["steps"]["lock_after_wait"] = {"held": False}

    # 5. app really closed (runner's own tests; any unknown => not closed).
    try:
        closed, detail = plan.backend.app_state(plan.host, plan.ports, (state or {}).get("stale_sandboxes", []),
                                                plan.settle)
    except Exception as e:
        out["steps"]["app_closed"] = {"ok": False, "error": repr(e)}
        out["result"] = "app state unknown: no restore run (look at the TV)"
        return out
    out["steps"]["app_closed"] = {"ok": closed, **detail}
    if not closed:
        out["result"] = "app may be open: no restore run (look at the TV)"
        return out

    # 6. finish a pending restore through the sanctioned path.
    restore_ok = True
    if pend:
        if not plan.go:
            out["steps"]["restore_env"] = {"ran": False, "pending": {k: e.get("batch") for k, e in pend.items()},
                                           "note": "--dry: a restore is still pending (would run --restore-env --go)"}
            restore_ok = False     # a pending restore left undone is NOT a clean way back
        elif plan.backend.lock_held(plan.out_root):
            out["steps"]["restore_env"] = {"ran": False, "note": "runner took .auto-run.lock before restore"}
            out["result"] = "runner still running (.auto-run.lock held); nothing done"
            return out
        else:
            latch_before = out["latch_set"]
            try:
                rc, log = plan.backend.run_restore_env(plan.runner, plan.host, plan.out_root, plan.go)
            except Exception as e:
                out["steps"]["restore_env"] = {"ran": True, "rc": None, "ok": False, "error": repr(e)}
                out["result"] = "needs a look: restore did not finish (" + type(e).__name__ + ")"
                return out
            # confirm the state really changed (ALL THREE pending keys gone) and the latch did not.
            state2, pend2, err2 = read_state(plan)
            cleared = (err2 is None) and not pend2
            latch_after = latch_set(state2) if err2 is None else latch_before
            out["latch_set"] = latch_after
            restore_ok = (rc == 0) and cleared and (latch_after == latch_before)
            out["steps"]["restore_env"] = {"ran": True, "rc": rc, "ok": restore_ok, "pending_cleared": cleared,
                                           "latch_unchanged": latch_after == latch_before,
                                           "still_pending": sorted(pend2 or {}), "state_reread_error": err2,
                                           "tail": log[-400:]}
    else:
        out["steps"]["restore_env"] = {"ran": False, "note": "nothing pending (" + ", ".join(PENDING_KEYS) + ")"}

    # 7. config check (read-only).
    status, got = config_sha_check(plan)
    out["steps"]["config_sha"] = {"status": status, "got": (got or "")[:16],
                                  "begin": (_norm_sha(plan.begin_config_sha) or "")[:16]}
    config_ok = status in ("match", "no-begin")

    # 7b. final re-check right before the verdict: the latch or the lock may have changed during the reads/restore
    #     above. The verdict uses this freshest latch, and a runner that has since taken the lock blocks a clean OK.
    state_f, _pf, err_f = read_state(plan)
    if err_f:
        out["latch_set"] = None
        out["steps"]["final_check"] = {"ok": False, "error": err_f}
        out["result"] = f"needs a look: {err_f}"
        return out
    out["latch_set"] = latch_set(state_f)
    runner_now = plan.backend.lock_held(plan.out_root)
    out["steps"]["final_check"] = {"ok": True, "latch_set": out["latch_set"], "lock_held": runner_now}

    # 8. verdict. A set latch, or a runner that has since started, is never a clean way back.
    out["ok"] = restore_ok and config_ok and not out["latch_set"] and not runner_now
    if out["ok"]:
        out["result"] = "way back OK"
    else:
        why = []
        if not restore_ok:
            why.append("restore pending/failed" if pend else "restore failed")
        if not config_ok:
            why.append(f"config {status}")
        if out["latch_set"]:
            why.append("stop latch set (a human clears it)")
        if runner_now:
            why.append("runner started (.auto-run.lock held)")
        out["result"] = "needs a look (" + "; ".join(why) + ")"
    return out


def main(argv):
    ap = argparse.ArgumentParser(description="way-back helper after a no_answer")
    ap.add_argument("--host", required=True)
    ap.add_argument("--out-root", required=True)
    ap.add_argument("--runner", default=RUNNER,
                    help="the runner; a relative name is looked for in ../runner/ first, then beside wayback.py")
    ap.add_argument("--begin-config-sha", default=None)
    ap.add_argument("--timeout", type=float, default=600)
    ap.add_argument("--step", type=float, default=5)
    ap.add_argument("--ports", type=parse_ports, default=None,
                    help="comma-separated payload ports that must answer (default: "
                         + ",".join(str(p) for p in PAYLOAD_PORTS.values())
                         + "); must include 8080 and 8765, the app check needs websrv and nowplaying")
    ap.add_argument("--dry", action="store_true", help="probe + decide, but don't run --restore-env")
    a = ap.parse_args(argv)
    plan = Plan(host=a.host, out_root=a.out_root, runner=a.runner, begin_config_sha=a.begin_config_sha,
                timeout=a.timeout, step=a.step, ports=a.ports, go=not a.dry)
    r = wayback(plan)
    print(json.dumps(r, indent=1))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
