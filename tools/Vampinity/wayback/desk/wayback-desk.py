#!/usr/bin/env python3
"""Desk test for wayback.py (PS5 tools chat, 3 Dec 2026; rewritten after a review the same day).

Two parts:
  A. FAKE-backend behaviour cases: every decision branch of wayback().
  B. REAL-backend path cases: RealBackend.read_state against scratch auto-run-state.json files (good/corrupt/
     non-dict/missing), the flock probe against a real .auto-run.lock, run_restore_env against a stub runner
     (rc 0, rc 1, bad path, timeout, and rc 0 with the restore still pending), and config_sha/app_state/list_dir
     against a loopback /fs server. It also asserts wayback's STATE_FILE and CONFIG_PATH match auto-run.py's.

No console, no network beyond 127.0.0.1. Run: python3 -I desk/wayback-desk.py"""
import contextlib, copy, http.server, io, json, os, re, socket, sys, tempfile, threading, time, fcntl
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.path.insert(0, str(TOOLS))
import wayback  # noqa: E402

PASS, FAIL = [], []


def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("PASS " if cond else "FAIL ") + name + (("  -- " + detail) if detail and not cond else ""))


# --------------------------------------------------------------------------- A. fake backend
class Fake:
    """A stand-in console + state. Flags drive each branch."""
    def __init__(self, up=True, up_after=0, drop_port=None, closed=True, state=None, raise_state=False,
                 sha=None, restore_rc=0, restore_raises=None, restore_clears=True, restore_sets_latch=False,
                 lock=False, latch_after=False, lock_after=False, lock_from=None, app_raises=False,
                 restore_leaves=None):
        self.restore_leaves = restore_leaves   # a pending key the fake restore leaves behind
        self.up, self.up_after, self.drop_port, self.closed = up, up_after, drop_port, closed
        self.state = copy.deepcopy(state) if state else {}
        self.raise_state, self.sha = raise_state, sha
        self.restore_rc, self.restore_raises = restore_rc, restore_raises
        self.restore_clears, self.restore_sets_latch, self.lock = restore_clears, restore_sets_latch, lock
        self.latch_after = latch_after
        self.lock_from = 2 if lock_after else lock_from   # probe index (1-based) from which lock_held returns True
        self.app_raises = app_raises
        self.calls = 0
        self.state_reads = 0
        self.lock_probes = 0
        self.restore_called = False

    def ping(self, host):
        self.calls += 1
        return self.up and self.calls > self.up_after

    def port_open(self, host, port):
        if not (self.up and self.calls > self.up_after):
            return False
        return port != self.drop_port

    def app_state(self, host, ports, stale, settle):
        if self.app_raises:
            raise RuntimeError("sandbox listing timed out (fake)")
        return self.closed, {"eden_steady": self.closed, "own_app_sandboxes": "none", "other_games": "none",
                             "nowplaying_running": False if self.closed else True}

    def config_sha(self, host, port):
        return self.sha

    def read_state(self, out_root):
        self.state_reads += 1
        if self.raise_state:
            raise wayback.StateError("corrupt (fake)")
        if self.latch_after and self.state_reads >= 2:
            self.state = {**self.state, "stopped": {"kind": "x", "test": "t", "when": "now"}}
        return self.state

    def lock_held(self, out_root):
        self.lock_probes += 1
        if self.lock_from and self.lock_probes >= self.lock_from:
            return True
        return self.lock

    def hold_set(self, out_root):
        return False

    def run_restore_env(self, runner, host, out_root, go):
        self.restore_called = True
        if self.restore_raises:
            raise self.restore_raises
        if self.restore_rc == 0 and self.restore_clears:
            for key in wayback.PENDING_KEYS:                 # like the runner: --restore-env --go puts all three back
                if key != self.restore_leaves:
                    self.state.pop(key, None)
        if self.restore_sets_latch:
            self.state["stopped"] = {"kind": "x", "test": "t", "when": "now"}
        return self.restore_rc, "stub restore log"


def wb(fake, **plan_kw):
    kw = dict(host="127.0.0.1", out_root="/x", backend=fake, timeout=1, step=0, stable_samples=1)
    kw.update(plan_kw)
    return wayback.wayback(wayback.Plan(**kw))


PEND = {"pending_restore": {"batch": "t221psq", "host": "127.0.0.1", "before": {}}}

# 1 happy path: up, closed, pending cleared by rc0, sha match
r = wb(Fake(state=dict(PEND), sha="ab" * 32), begin_config_sha="ab" * 32)
check("1 happy path -> way back OK", r["ok"] and r["result"] == "way back OK", json.dumps(r))

# 2 console never up
r = wb(Fake(up=False, state=dict(PEND)))
check("2 console never up", (not r["ok"]) and r["result"] == "console still down" and r["latch_set"] is False)

# 3 payloads missing (ping up, one port down)
r = wb(Fake(drop_port=8082))
check("3 payloads missing", (not r["ok"]) and r["result"] == "payloads missing", json.dumps(r["steps"]["wait_ready"]))

# 4 app may be open
r = wb(Fake(closed=False, state=dict(PEND)))
f_open = Fake(closed=False, state=dict(PEND))
r = wb(f_open)
check("4 app may be open -> no restore", (not r["ok"]) and "app may be open" in r["result"]
      and not f_open.restore_called)

# 5 no pending, sha match -> OK
r = wb(Fake(sha="cd" * 32), begin_config_sha="CD" * 32)   # also tests case/‘sha256:’ normalisation
check("5 no pending, sha match -> OK", r["ok"] and r["steps"]["config_sha"]["status"] == "match")

# 6 config differ
r = wb(Fake(sha="11" * 32), begin_config_sha="22" * 32)
check("6 config differ -> needs a look", (not r["ok"]) and "config differ" in r["result"])

# 7 config unread (begin given, read fails)
r = wb(Fake(sha=None), begin_config_sha="33" * 32)
check("7 config unread -> needs a look", (not r["ok"]) and "config unread" in r["result"])

# 8 no begin sha, no pending -> OK
r = wb(Fake(sha=None))
check("8 no begin sha -> OK", r["ok"] and r["steps"]["config_sha"]["status"] == "no-begin")

# 9 state unreadable -> needs a look, nothing done
f = Fake(raise_state=True)
r = wb(f)
check("9 state unreadable -> needs a look", (not r["ok"]) and "needs a look" in r["result"]
      and not f.restore_called and r["steps"]["state"]["ok"] is False)

# 10 pending_restore not a dict
r = wb(Fake(state={"pending_restore": ["not", "a", "dict"]}))
check("10 non-dict pending -> needs a look", (not r["ok"]) and "needs a look" in r["result"])

# 11 latch set, otherwise fine -> not OK, latch reported
r = wb(Fake(state={"stopped": {"kind": "hang", "test": "t", "when": "now"}}))
check("11 latch set -> not OK + reported", (not r["ok"]) and r["latch_set"] is True and "stop latch set" in r["result"])

# 12 host mismatch pending -> needs a look, no probe/restore
f = Fake(state={"pending_restore": {"batch": "b", "host": "127.0.0.9", "before": {}}})
r = wb(f)
check("12 host mismatch -> needs a look, no restore", (not r["ok"]) and "belongs to 127.0.0.9" in r["result"]
      and not f.restore_called and "wait_ready" not in r["steps"])

# 13 lock held -> runner still running
f = Fake(lock=True, state=dict(PEND))
r = wb(f)
check("13 lock held -> runner still running", (not r["ok"]) and "runner still running" in r["result"]
      and not f.restore_called)

# 14 --dry with pending -> needs a look, restore not run
f = Fake(state=dict(PEND))
r = wb(f, go=False)
check("14 dry+pending -> not OK, no restore", (not r["ok"]) and not f.restore_called
      and r["steps"]["restore_env"]["ran"] is False)

# 15 restore rc 1 -> needs a look
r = wb(Fake(state=dict(PEND), restore_rc=1))
check("15 restore rc1 -> needs a look", (not r["ok"]) and "restore" in r["result"]
      and r["steps"]["restore_env"]["ok"] is False)

# 16 restore rc 0 but pending NOT cleared -> needs a look
r = wb(Fake(state=dict(PEND), restore_rc=0, restore_clears=False))
check("16 rc0 but pending remains -> needs a look",
      (not r["ok"]) and r["steps"]["restore_env"]["pending_cleared"] is False)

# 17 restore raises (timeout) -> needs a look, did not finish
import subprocess as _sp  # noqa: E402
r = wb(Fake(state=dict(PEND), restore_raises=_sp.TimeoutExpired(cmd="x", timeout=300)))
check("17 restore timeout -> did not finish", (not r["ok"]) and "did not finish" in r["result"])

# 18 restore rc0 clears pending but SETS the latch -> not OK (latch changed)
r = wb(Fake(state=dict(PEND), restore_rc=0, restore_clears=True, restore_sets_latch=True))
check("18 restore changed the latch -> not OK",
      (not r["ok"]) and (r["latch_set"] is True) and (r["steps"]["restore_env"]["latch_unchanged"] is False))

# 19 latch appears on the re-read after the wait -> not OK, latch reported from the fresh read
r = wb(Fake(sha="ab" * 32, latch_after=True), begin_config_sha="ab" * 32)
check("19 latch flips set during the wait -> not OK",
      (not r["ok"]) and r["latch_set"] is True and "state_after_wait" in r["steps"])

# 20 runner takes the lock during the wait -> runner still running, no restore
f = Fake(state=dict(PEND), lock_after=True)
r = wb(f)
check("20 lock flips held during the wait -> runner still running",
      (not r["ok"]) and "runner still running" in r["result"] and not f.restore_called
      and r["steps"]["lock_after_wait"]["held"] is True)

# 21 state unreadable on the re-read after the wait -> needs a look, latch None
class FlipCorrupt(Fake):
    def read_state(self, out_root):
        self.state_reads += 1
        if self.state_reads >= 2:
            raise wayback.StateError("corrupt on re-read")
        return self.state
r = wb(FlipCorrupt(state=dict(PEND)))
check("21 state corrupt on re-read -> needs a look, latch None",
      (not r["ok"]) and "needs a look" in r["result"] and r["latch_set"] is None)

# 22 begin sha given but empty/whitespace -> bad-begin, needs a look (NOT a silent OK)
for label, bad in [("empty", ""), ("whitespace", "   "), ("too short", "abc123"),
                   ("non-hex", "z" * 64), ("65 hex", "a" * 65)]:
    r = wb(Fake(sha="ab" * 32), begin_config_sha=bad)
    check(f"22 bad begin sha ({label}) -> needs a look",
          (not r["ok"]) and r["steps"]["config_sha"]["status"] == "bad-begin", json.dumps(r["steps"]["config_sha"]))

# 23 begin sha None (not given) -> no-begin, OK; begin sha valid but normalised (sha256:/upper) -> match
r = wb(Fake(sha="ab" * 32), begin_config_sha=None)
check("23a begin None -> no-begin OK", r["ok"] and r["steps"]["config_sha"]["status"] == "no-begin")
r = wb(Fake(sha="ab" * 32), begin_config_sha="SHA256:" + "AB" * 32)
check("23b begin 'sha256:'+upper -> match", r["ok"] and r["steps"]["config_sha"]["status"] == "match")

# 24 console up but never stable before the timeout -> "console not stable", not "payloads missing"
r = wb(Fake(), stable_samples=3, timeout=0, step=0)
check("24 up but not stable -> console not stable", (not r["ok"]) and r["result"] == "console not stable",
      json.dumps(r["steps"]["wait_ready"]))

# 24b wait_ready directly: all up, stable_samples unreachable -> reason + no false 'missing'
ok, det = wayback.wait_ready(wayback.Plan(host="h", out_root="/x", backend=Fake(), stable_samples=3,
                                          timeout=0, step=0))
check("24b wait_ready all-up-unstable reason", (not ok) and det["reason"].startswith("up but not stable")
      and det["still_down"] == ["(none: all up but unstable)"], json.dumps(det))

# 25 runner takes the lock between app_closed and the restore (3rd probe) -> no restore
f = Fake(state=dict(PEND), lock_from=3)
r = wb(f)
check("25 lock held right before restore -> runner still running, no restore",
      (not r["ok"]) and "runner still running" in r["result"] and not f.restore_called)

# 26 runner starts after a clean restore (final re-check, 4th probe) -> not a clean OK
f = Fake(state=dict(PEND), sha="ab" * 32, lock_from=4)
r = wb(f, begin_config_sha="ab" * 32)
check("26 runner started at the final check -> not OK",
      (not r["ok"]) and "runner started" in r["result"] and f.restore_called
      and r["steps"]["final_check"]["lock_held"] is True)

# 27 app_state raising -> app state unknown, no restore, hold_ps5 still present
f = Fake(state=dict(PEND), app_raises=True)
r = wb(f)
check("27 app_state raises -> unknown, no restore", (not r["ok"]) and "app state unknown" in r["result"]
      and not f.restore_called and "hold_ps5" in r)

# 28 hold_ps5 present even on the earliest return (state unreadable, before any report_state)
r = wb(Fake(raise_state=True))
check("28 hold_ps5 on the earliest return", "hold_ps5" in r)

# 29 nan / inf / negative timeout refused at Plan construction
for bad in (float("nan"), float("inf"), -1):
    try:
        wayback.Plan(host="h", out_root="/x", backend=Fake(), timeout=bad); ok2 = False
    except ValueError:
        ok2 = True
    check(f"29 timeout {bad} refused", ok2)

# 30-35 warm_pending / cold_pending count as pending too (the runner's --restore-env --go puts them back as well)
WARM = {"warm_pending": {"batch": "w1", "host": "127.0.0.1", "note": {"trees": {}}}}
COLD = {"cold_pending": {"batch": "c1", "run": "r1", "host": "127.0.0.1", "note": {"items": []}}}
f = Fake(state=dict(WARM))
r = wb(f)
check("30 warm_pending only -> restore runs, cleared -> OK", r["ok"] and f.restore_called
      and r["steps"]["restore_env"]["pending_cleared"] is True and r["steps"]["state"]["pending"] == ["warm_pending"],
      json.dumps(r))
f = Fake(state=dict(WARM), restore_leaves="warm_pending")
r = wb(f)
check("31 warm_pending left after the restore -> not OK", (not r["ok"]) and f.restore_called
      and r["steps"]["restore_env"]["pending_cleared"] is False
      and r["steps"]["restore_env"]["still_pending"] == ["warm_pending"], json.dumps(r))
f = Fake(state=dict(COLD))
r = wb(f)
check("32 cold_pending only -> restore runs, cleared -> OK", r["ok"] and f.restore_called, json.dumps(r))
f = Fake(state=dict(COLD), restore_leaves="cold_pending")
r = wb(f)
check("32b cold_pending left after the restore -> not OK", (not r["ok"]) and f.restore_called
      and "restore pending/failed" in r["result"])
f = Fake(state={**PEND, **WARM, **COLD}, restore_leaves="cold_pending")
r = wb(f)
check("33 all three pending, one left behind -> not OK (all three must go)", (not r["ok"]) and f.restore_called
      and r["steps"]["restore_env"]["still_pending"] == ["cold_pending"])
f = Fake(state={**PEND, **WARM, **COLD})
r = wb(f)
check("33b all three pending, all gone after the restore -> OK", r["ok"] and f.restore_called and not f.state)
for key, entry in (("warm_pending", WARM["warm_pending"]), ("cold_pending", COLD["cold_pending"])):
    f = Fake(state={key: {**entry, "host": "127.0.0.9"}})
    r = wb(f)
    check(f"34 {key} for another host -> needs a look, no probe/restore",
          (not r["ok"]) and f"{key} belongs to 127.0.0.9" in r["result"] and not f.restore_called
          and "wait_ready" not in r["steps"], r["result"])
    r = wb(Fake(state={key: ["not", "a", "dict"]}))
    check(f"34b {key} not a dict -> needs a look", (not r["ok"]) and "needs a look" in r["result"])
f = Fake(state=dict(WARM))
r = wb(f, go=False)
check("35 dry + warm_pending -> not OK, no restore", (not r["ok"]) and not f.restore_called
      and r["steps"]["restore_env"]["pending"] == {"warm_pending": "w1"})

# 36 --ports: comma-separated ints -> Plan.ports, names kept for known ports; default unchanged
check("36a --ports 8080,2121 -> websrv+ftp", wayback.parse_ports("8080, 2121") == {"websrv": 8080, "ftp": 2121})
check("36b --ports unknown port named port<N>", wayback.parse_ports("8080,9090") == {"websrv": 8080, "port9090": 9090})
for bad in ("", "80a", "0", "70000"):
    try:
        wayback.parse_ports(bad); ok2 = False
    except Exception:
        ok2 = True
    check(f"36c --ports {bad!r} refused", ok2)
seen = {}
_orig_plan = wayback.Plan
class SpyPlan(_orig_plan):
    def __init__(self, *a, **kw):
        seen["ports"] = kw.get("ports")
        super().__init__(*a, **kw)
wayback.Plan = SpyPlan
try:
    with tempfile.TemporaryDirectory() as d:
        Path(d, wayback.STATE_FILE).write_text("{}")
        _origrb = wayback.RealBackend
        wayback.RealBackend = lambda: Fake(state={})
        try:
            rc = wayback.main(["--host", "127.0.0.1", "--out-root", d, "--step", "0", "--ports", "8080,2121,8765"])
            check("36d main --ports reaches Plan.ports and passes with only those ports",
                  rc == 0 and seen["ports"] == {"websrv": 8080, "ftp": 2121, "nowplaying": 8765})
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = wayback.main(["--host", "127.0.0.1", "--out-root", d, "--step", "0", "--ports", "8080,2121"])
            res = json.loads(buf.getvalue())
            check("36d2 main --ports 8080,2121 (no nowplaying) -> refused up front, rc 1",
                  rc == 1 and res["result"].startswith("refused: the app check needs nowplaying (8765)")
                  and "wait_ready" not in res["steps"], json.dumps(res))
            wayback.main(["--host", "127.0.0.1", "--out-root", d, "--step", "0"])
            check("36e no --ports -> Plan default (all five)", seen["ports"] is None)
        finally:
            wayback.RealBackend = _origrb
finally:
    wayback.Plan = _orig_plan
r = wb(Fake(drop_port=8084), ports={"websrv": 8080, "ftp": 2121, "nowplaying": 8765})
check("36f Payload Manager down but not in ports -> wait passes", r["steps"]["wait_ready"]["ok"] is True)

# 39 a port list without websrv or nowplaying is refused UP FRONT (GBB on PR #61): strict app check kept, but no
#    full-timeout wait first; the local state read still runs, so latch/pending are reported; nothing probed or run
f = Fake(state=dict(PEND))
r = wb(f, ports={"websrv": 8080, "ftp": 2121}, timeout=600)
check("39a no nowplaying -> refused, names 8765, no probe, no restore",
      (not r["ok"]) and r["result"] == ("refused: the app check needs nowplaying (8765); add it to --ports "
                                         "(nothing probed, nothing done)")
      and f.calls == 0 and f.lock_probes == 0 and not f.restore_called and "wait_ready" not in r["steps"],
      json.dumps(r))
check("39b the refusal still reports the pending restore", r["steps"]["state"]["pending"] == ["pending_restore"],
      json.dumps(r["steps"]))
f = Fake()
r = wb(f, ports={"ftp": 2121, "nowplaying": 8765})
check("39c no websrv -> refused, names 8080", (not r["ok"]) and "needs websrv (8080);" in r["result"] and f.calls == 0,
      r.get("result", ""))
r = wb(Fake(), ports={"ftp": 2121})
check("39d neither -> refused, names both", "needs websrv (8080) and nowplaying (8765);" in r.get("result", ""),
      r.get("result", ""))
r = wb(Fake(state={"stopped": {"kind": "x", "test": "t", "when": "now"}}), ports={"websrv": 8080})
check("39e latch set + refused -> latch still reported", (not r["ok"]) and r["latch_set"] is True
      and r["result"].startswith("refused:"), json.dumps(r))
r = wb(Fake(state=dict(PEND), sha="ab" * 32), begin_config_sha="ab" * 32, ports=dict(wayback.PAYLOAD_PORTS))
check("39f default five ports -> not refused (way back OK)", r["ok"] and "ports" not in r["steps"], json.dumps(r))

# 37 ping wait flag: -W on Linux (-t is TTL there), -t on macOS; count flag the same
check("37a ping on Linux uses -W 2", wayback.ping_argv("h", "Linux") == ["ping", "-c", "1", "-W", "2", "h"])
check("37b ping on Darwin uses -t 2", wayback.ping_argv("h", "Darwin") == ["ping", "-c", "1", "-t", "2", "h"])
_orig_sys = wayback.platform.system
try:
    wayback.platform.system = lambda: "Linux"
    lin = wayback.ping_argv("h")
    wayback.platform.system = lambda: "Darwin"
    mac = wayback.ping_argv("h")
finally:
    wayback.platform.system = _orig_sys
check("37c ping flag follows platform.system()", "-W" in lin and "-t" not in lin and "-t" in mac and "-W" not in mac)

# 38 runner default: in-repo ../runner/<name> first, then beside wayback.py, absolute kept
with tempfile.TemporaryDirectory() as d:
    here = Path(d, "wayback"); here.mkdir()
    name = "runner-stub.py"
    check("38a nothing there -> the in-repo path", wayback.resolve_runner(name, str(here))
          == str(Path(d, "runner", name)))
    Path(here, name).write_text("")
    check("38b only beside -> beside", wayback.resolve_runner(name, str(here)) == str(Path(here, name)))
    Path(d, "runner").mkdir(); Path(d, "runner", name).write_text("")
    check("38c in-repo present -> in-repo wins", wayback.resolve_runner(name, str(here))
          == str(Path(d, "runner", name)))
    check("38d absolute kept", wayback.resolve_runner("/abs/x.py", str(here)) == "/abs/x.py")


# --------------------------------------------------------------------------- B. real backend, scratch only
rb = wayback.RealBackend()

with tempfile.TemporaryDirectory() as d:
    # R1 good state
    Path(d, wayback.STATE_FILE).write_text(json.dumps({"pending_restore": {"host": "h"}, "stopped": {"k": 1}}))
    st = rb.read_state(d)
    check("R1 read_state good", st.get("pending_restore", {}).get("host") == "h" and wayback.latch_set(st) is True)

    # R2 corrupt
    Path(d, wayback.STATE_FILE).write_text("{not json")
    try:
        rb.read_state(d); ok = False
    except wayback.StateError:
        ok = True
    check("R2 read_state corrupt -> StateError", ok)

    # R3 non-dict (a JSON list)
    Path(d, wayback.STATE_FILE).write_text("[1,2,3]")
    try:
        rb.read_state(d); ok = False
    except wayback.StateError:
        ok = True
    check("R3 read_state non-dict -> StateError", ok)

    # R4 missing file -> StateError (a real batch always saves it, so a missing file = wrong out_root)
    os.remove(Path(d, wayback.STATE_FILE))
    try:
        rb.read_state(d); ok = False
    except wayback.StateError:
        ok = True
    check("R4 read_state missing file -> StateError (wrong out_root)", ok)

    # R4b out_root not a directory -> StateError
    try:
        rb.read_state(os.path.join(d, "no-such-dir")); ok = False
    except wayback.StateError:
        ok = True
    check("R4b read_state non-dir out_root -> StateError", ok)

    # R5 lock probe: no file -> False
    check("R5a no lock file -> not held", rb.lock_held(d) is False)
    lockp = Path(d, wayback.LOCK_FILE)
    lockp.write_text("")
    check("R5b lock file, unlocked -> not held", rb.lock_held(d) is False)
    held = open(lockp, "w")
    fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
    check("R5c lock held elsewhere -> held", rb.lock_held(d) is True)
    fcntl.flock(held, fcntl.LOCK_UN); held.close()
    check("R5d lock released -> not held", rb.lock_held(d) is False)

    # R6 run_restore_env against a stub runner
    stub = Path(d, "stub-runner.py")
    stub.write_text("import sys\n"
                    "sys.exit(0 if '--go' in sys.argv else 7)\n")
    rc, log = rb.run_restore_env(str(stub), "h", d, True)
    check("R6a stub runner rc0", rc == 0)
    rc, log = rb.run_restore_env(str(stub), "h", d, False)
    check("R6b stub runner rc7 (no --go)", rc == 7)
    rc, log = rb.run_restore_env(str(Path(d, "does-not-exist.py")), "h", d, True)
    check("R6c bad runner path -> non-zero rc (restore fails, safe)", rc != 0)

    # R6d timeout: a stub that sleeps, with RESTORE_TIMEOUT dropped to 1 s
    class FastRestore(wayback.RealBackend):
        RESTORE_TIMEOUT = 1
    sleeper = Path(d, "sleeper.py")
    sleeper.write_text("import time\ntime.sleep(5)\n")
    try:
        FastRestore().run_restore_env(str(sleeper), "h", d, True); ok = False
    except _sp.TimeoutExpired:
        ok = True
    check("R6d restore timeout -> TimeoutExpired (wayback catches it)", ok)

# R7 loopback /fs server for config_sha + app_state + list_dir
CONFIG_BYTES = b'{"switches":{"EDEN_UP":1}}'
import hashlib as _hl  # noqa: E402
CONFIG_SHA = _hl.sha256(CONFIG_BYTES).hexdigest()
EDEN_SIZE = 4096
MTIME = 1733200000
STALE_KEY = f"PPSA98515_000@{MTIME}"
SRV = {"empty_sandbox": True, "now": {"code": 200, "body": {"running": False}}}


class FsHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        from urllib.parse import urlparse, unquote
        u = urlparse(self.path)
        path = unquote(u.path)
        fmt_json = "fmt=json" in (u.query or "")
        if path == "/fs" + wayback.CONFIG_PATH and not fmt_json:
            body = CONFIG_BYTES
        elif path == "/fs" + wayback.EDEN_LOG_DIR and fmt_json:
            body = json.dumps([{"name": "eden_log.txt", "size": EDEN_SIZE}]).encode()
        elif path == "/fs/mnt/sandbox" and fmt_json:
            entries = [] if SRV["empty_sandbox"] else [{"name": "PPSA98515_000", "mtime": MTIME}]
            body = json.dumps(entries).encode()
        elif path.startswith("/fs/mnt/sandbox/") and fmt_json:
            body = json.dumps([{"name": "data"}, {"name": "mnt"}]).encode()  # looks mounted
        elif path == "/now":
            if SRV["now"]["code"] != 200:
                self.send_response(SRV["now"]["code"]); self.end_headers(); return
            body = json.dumps(SRV["now"]["body"]).encode()
        else:
            self.send_response(404); self.end_headers(); return
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)


srv = http.server.HTTPServer(("127.0.0.1", 0), FsHandler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
ports = {"websrv": port, "ftp": port, "pldmgr": port, "nowplaying": port, "garlic": port}

check("R7a config_sha over /fs raw bytes", rb.config_sha("127.0.0.1", port) == CONFIG_SHA)
check("R7b list_dir ?fmt=json", "eden_log.txt" in rb.list_dir("127.0.0.1", port, wayback.EDEN_LOG_DIR))
closed, det = rb.app_state("127.0.0.1", ports, [], settle=0)
check("R7c app_state closed (empty sandbox, eden steady, nowplaying running:false)", closed is True, json.dumps(det))
SRV["empty_sandbox"] = False      # now a PPSA98515 sandbox with a data mount shows up
closed, det = rb.app_state("127.0.0.1", ports, [], settle=0)
check("R7d app_state NOT closed (own sandbox mounted)", closed is False and det["own_app_sandboxes"] == [STALE_KEY],
      json.dumps(det))
closed, det = rb.app_state("127.0.0.1", ports, [STALE_KEY], settle=0)
check("R7e app_state closed again when that sandbox@mtime is in stale_sandboxes", closed is True, json.dumps(det))
# nowplaying must say running:false with no title_id; anything else fails closed
SRV["empty_sandbox"] = True
for label, now, want_closed in [("404", {"code": 404, "body": {}}, False),
                                ("empty {}", {"code": 200, "body": {}}, False),
                                ("title_id only", {"code": 200, "body": {"title_id": "PPSA99600"}}, False),
                                ("running true", {"code": 200, "body": {"running": True}}, False),
                                ("running false + title", {"code": 200, "body": {"running": False,
                                                                                "title_id": "PPSA98515"}}, False),
                                ("running false, no title", {"code": 200, "body": {"running": False}}, True)]:
    SRV["now"] = now
    closed, det = rb.app_state("127.0.0.1", ports, [], settle=0)
    check(f"R7f nowplaying {label} -> closed={want_closed}", closed is want_closed, json.dumps(det))
srv.shutdown()

# R8 the filenames/paths wayback uses must match the runner's (the two blockers). Needs the runner present (the
# in-repo ../runner/ folder, or beside this tool), so skip cleanly when it is absent.
_runner = Path(wayback.resolve_runner(wayback.RUNNER))
if _runner.exists():
    src = _runner.read_text()
    check("R8a STATE_FILE matches runner load_state", f'"{wayback.STATE_FILE}"' in src and "load_state" in src)
    m = re.search(r'CONFIG\s*=\s*DATA\s*\+\s*"(/config/eglantineps5\.json)"', src)
    check("R8b CONFIG_PATH matches runner CONFIG", bool(m) and wayback.CONFIG_PATH.endswith(m.group(1)))
    check("R8c LOCK_FILE matches runner only_one_run", f'"{wayback.LOCK_FILE}"' in src and "only_one_run" in src)
    nxt = TOOLS / "next" / "auto-run.py"
    if nxt.exists():
        nsrc = nxt.read_text()
        check("R8d next runner agrees on CONFIG + state file",
              "/config/eglantineps5.json" in nsrc and wayback.STATE_FILE in nsrc)
else:
    print("note: R8/R10 skipped (the runner auto-run.py is not present next to this tool)")

# R10 the REAL runner accepts wayback's --restore-env argv (go=False: nothing is sent to the console)
if _runner.exists():
    with tempfile.TemporaryDirectory() as d:
        rc, log = rb.run_restore_env(str(_runner), "127.0.0.1", d, go=False)   # no state file
        check("R10a real runner --restore-env, no state -> rc0", rc == 0 and "Nothing to restore" in log, log[-200:])
        Path(d, wayback.STATE_FILE).write_text(json.dumps(
            {"pending_restore": {"batch": "t221psq", "host": "127.0.0.1", "before": {}}}))
        rc, log = rb.run_restore_env(str(_runner), "127.0.0.1", d, go=False)   # pending for this host, no --go
        check("R10b real runner --restore-env, pending, no --go -> rc0", rc == 0 and "--go" in log, log[-200:])

# R9 main() exit code on a down console (loopback, nothing listening) -> 1, no console contact. A valid (empty) state
# file is present so it reaches the wait, not the missing-state stop.
with tempfile.TemporaryDirectory() as d:
    Path(d, wayback.STATE_FILE).write_text("{}")
    rc = wayback.main(["--host", "127.0.0.1", "--out-root", d, "--timeout", "0.2", "--step", "0", "--dry"])
    check("R9 main() returns 1 when the console is down", rc == 1)

# R9b main() on a wrong --out-root (no state file) -> 1 (needs a look), nothing touched
with tempfile.TemporaryDirectory() as d:
    rc = wayback.main(["--host", "127.0.0.1", "--out-root", d, "--timeout", "0.2", "--step", "0", "--dry"])
    check("R9b main() returns 1 on a wrong out-root (no state file)", rc == 1)

# R9c main() returns 0 on a clean way back (a happy backend swapped in for RealBackend)
with tempfile.TemporaryDirectory() as d:
    _orig = wayback.RealBackend
    wayback.RealBackend = lambda: Fake(state={})      # up, closed, no pending, no begin sha -> way back OK
    try:
        rc = wayback.main(["--host", "127.0.0.1", "--out-root", d, "--step", "0"])
    finally:
        wayback.RealBackend = _orig
    check("R9c main() returns 0 on a clean way back", rc == 0)


# --------------------------------------------------------------------------- source rule: never writes the latch
wsrc = (TOOLS / "wayback.py").read_text()
bad = re.findall(r'\[["\']stopped["\']\]\s*=|\.pop\(\s*["\']stopped["\']|del .*stopped', wsrc)
check("SRC never assigns/pops/deletes state['stopped']", bad == [], repr(bad))
write_opens = re.findall(r'open\([^)]*,\s*["\'][^"\']*[wax+][^"\']*["\']', wsrc)
os_write_flags = [f for f in ("O_WRONLY", "O_RDWR", "O_CREAT", "O_APPEND", "O_TRUNC") if f in wsrc]
fs_writes = [x for x in ("os.remove", "os.unlink", "os.rename", "os.replace", "shutil.", ".write_text(",
                         ".write_bytes(", ".write(") if x in wsrc]
check("SRC no file writes/deletes (open 'w'/'a'/'x', os write flags, remove/rename/write*)",
      not write_opens and not os_write_flags and not fs_writes,
      repr(write_opens + os_write_flags + fs_writes))
check("SRC the one console write is auto-run.py --restore-env",
      wsrc.count('"--restore-env", "--host"') == 1 and wsrc.count("subprocess.run(argv") == 1)
check("SRC lock probe opens read-only (os.O_RDONLY)", "os.O_RDONLY" in wsrc)
check("SRC rejects nan/inf timeout (math.isfinite guard)", "math.isfinite" in wsrc)


print()
print(f"DESK wayback: {len(PASS)}/{len(PASS) + len(FAIL)}")
if FAIL:
    print("FAILED: " + ", ".join(FAIL))
sys.exit(1 if FAIL else 0)
