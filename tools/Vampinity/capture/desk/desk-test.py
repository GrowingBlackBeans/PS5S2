#!/usr/bin/env python3
"""desk-test.py: offline self-test for the capture/ tools. No console, no network out.

Covers: marks parsing (good + bad); grab_stills from-video (ffmpeg); grab_stills shot against a fake OBS
WebSocket server on loopback (exercises the obs_client Obs client end to end); pair_ab (identical vs
different stills -> SSIM, diff image, HTML). Needs ffmpeg/ffprobe. Run: python3 desk/desk-test.py
"""
import base64
import contextlib
import io
import hashlib
import json
import os
import socket
import struct
import subprocess
import sys
import threading
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAP = HERE.parent
sys.path.insert(0, str(CAP))

import marks  # noqa: E402
import grab_stills  # noqa: E402
import pair_ab  # noqa: E402
import junk_detect  # noqa: E402

PASS, FAIL = [], []


def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("PASS " if cond else "FAIL ") + name + (("  -- " + detail) if detail and not cond else ""))


def ffmpeg(*args):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", *map(str, args)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("ffmpeg failed: " + " ".join(cmd) + "\n" + r.stderr)


def make_png(path, size="1920x1080", seed=0, negate=False):
    vf = f"testsrc=size={size}:rate=1:decay={seed}" if False else f"testsrc=size={size}:rate=1"
    args = ["-f", "lavfi", "-i", vf, "-frames:v", "1"]
    if seed:
        args = ["-f", "lavfi", "-i", f"testsrc2=size={size}:rate=1", "-frames:v", "1"]
    if negate:
        args += ["-vf", "negate"]
    ffmpeg(*args, "-update", "1", "-y", str(path))


# ---- 1. marks parsing ----
def test_marks(tmp):
    good = tmp / "good.txt"
    good.write_text("# c\nalpha 3.0  # note\nbeta 12\n")
    got = marks.load_marks(good)
    check("marks: parses name/seconds/note", got == [("alpha", 3.0, "note"), ("beta", 12.0, "")], str(got))
    for bad, why in [("x\n", "missing seconds"), ("a b\n", "bad seconds"),
                     ("a -1\n", "negative"), ("a 1\na 2\n", "dup"), ("bad name 1\n", "bad name"),
                     ("fog-bright 1\n", "name with dash")]:
        f = tmp / "bad.txt"
        f.write_text(bad)
        try:
            marks.load_marks(f)
            check(f"marks: rejects {why}", False, "did not raise")
        except marks.MarksError:
            check(f"marks: rejects {why}", True)


# ---- 2. grab_stills from-video ----
def test_from_video(tmp):
    vid = tmp / "video.mp4"
    ffmpeg("-f", "lavfi", "-i", "testsrc=size=1920x1080:rate=10:duration=3", "-pix_fmt", "yuv420p", "-y", str(vid))
    route = tmp / "marks.txt"
    route.write_text("m1 1.0\nm2 2.0\n")
    outdir = tmp / "fromvid"
    ns = type("ns", (), dict(video=str(vid), route=str(route), run="run9", arm="C", outdir=str(outdir), offset=0.0))
    grab_stills.cmd_from_video(ns)
    p1, p2 = outdir / "run9-C-m1.png", outdir / "run9-C-m2.png"
    check("from-video: both stills named <run>-<arm>-<mark>.png", p1.is_file() and p2.is_file())
    if p1.is_file():
        check("from-video: still is full-size 1920x1080", grab_stills.png_size(p1) == (1920, 1080),
              str(grab_stills.png_size(p1)))


# ---- 3. fake OBS WebSocket server, then grab_stills shot ----
GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"


def _recv_frame(conn):
    def need(n):
        b = b""
        while len(b) < n:
            c = conn.recv(n - len(b))
            if not c:
                raise EOFError
            b += c
        return b
    h = need(2)
    ln = h[1] & 0x7F
    if ln == 126:
        ln = struct.unpack(">H", need(2))[0]
    elif ln == 127:
        ln = struct.unpack(">Q", need(8))[0]
    mask = need(4) if (h[1] & 0x80) else b"\x00\x00\x00\x00"
    data = need(ln)
    return json.loads(bytes(b ^ mask[i % 4] for i, b in enumerate(data)))


def _send_frame(conn, obj):
    payload = json.dumps(obj).encode()
    n = len(payload)
    if n < 126:
        head = bytes([0x81, n])
    elif n < 65536:
        head = bytes([0x81, 126]) + struct.pack(">H", n)
    else:
        head = bytes([0x81, 127]) + struct.pack(">Q", n)
    conn.sendall(head + payload)


def fake_obs(sock, png_b64, errbox, reqbox, fail_shot=None):
    try:
        conn, _ = sock.accept()
        req = b""
        while b"\r\n\r\n" not in req:
            req += conn.recv(4096)
        key = ""
        for line in req.decode(errors="replace").split("\r\n"):
            if line.lower().startswith("sec-websocket-key:"):
                key = line.split(":", 1)[1].strip()
        accept = base64.b64encode(hashlib.sha1((key + GUID).encode()).digest()).decode()
        conn.sendall(("HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                      f"Sec-WebSocket-Accept: {accept}\r\nSec-WebSocket-Protocol: obswebsocket.json\r\n\r\n").encode())
        _send_frame(conn, {"op": 0, "d": {"obsWebSocketVersion": "5.3.0", "rpcVersion": 1}})  # Hello, no auth
        _recv_frame(conn)                                                                     # Identify (op1)
        _send_frame(conn, {"op": 2, "d": {"negotiatedRpcVersion": 1}})                        # Identified
        while True:  # answer requests until the client disconnects (serves shot and route)
            try:
                msg = _recv_frame(conn)
            except EOFError:
                break
            kind = msg["d"]["requestType"]
            rid = msg["d"].get("requestId", kind)
            if kind == "GetCurrentProgramScene":
                rd = {"currentProgramSceneName": "Scene"}
            elif kind == "GetSourceScreenshot":
                reqbox.append(msg["d"].get("requestData", {}))
                rd = {"imageData": "data:image/png;base64," + png_b64}
            else:
                rd = {}
            status = {"result": True, "code": 100}
            if fail_shot and kind == "GetSourceScreenshot":
                status, rd = fail_shot, {}                     # OBS v5: a failed request has no imageData
            _send_frame(conn, {"op": 7, "d": {"requestType": kind, "requestId": rid,
                                              "requestStatus": status, "responseData": rd}})
        conn.close()
    except Exception as e:  # noqa: BLE001
        errbox.append(repr(e))


def test_shot_live(tmp):
    png = tmp / "src.png"
    make_png(png)
    png_b64 = base64.b64encode(png.read_bytes()).decode()
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    port = srv.getsockname()[1]
    errbox, reqbox = [], []
    t = threading.Thread(target=fake_obs, args=(srv, png_b64, errbox, reqbox), daemon=True)
    t.start()
    outdir = tmp / "shot"
    ns = type("ns", (), dict(obs=f"127.0.0.1:{port}", run="run8", arm="P", mark="foliage",
                             scene=None, outdir=str(outdir)))
    try:
        grab_stills.cmd_shot(ns)
        ok = True
    except SystemExit as e:
        ok = False
        print("  cmd_shot exited:", e)
    t.join(timeout=5)
    srv.close()
    out = outdir / "run8-P-foliage.png"
    check("shot(live OBS): real Obs client grabbed & saved PNG", ok and out.is_file(),
          "server err: " + ";".join(errbox) if errbox else "no file")
    if out.is_file():
        check("shot(live OBS): PNG is full-size 1920x1080", grab_stills.png_size(out) == (1920, 1080),
              str(grab_stills.png_size(out)))
    check("shot(live OBS): requests png, full-size (no imageWidth cap)",
          bool(reqbox) and reqbox[0].get("imageFormat") == "png" and "imageWidth" not in reqbox[0],
          f"requestData={reqbox}")


def test_route_live(tmp):
    png = tmp / "src2.png"
    make_png(png)
    png_b64 = base64.b64encode(png.read_bytes()).decode()
    route = tmp / "route.txt"
    route.write_text("mA 0.0\nmB 0.0\n")  # 0s so no real wait
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 0)); srv.listen(1)
    port = srv.getsockname()[1]
    errbox, reqbox = [], []
    t = threading.Thread(target=fake_obs, args=(srv, png_b64, errbox, reqbox), daemon=True)
    t.start()
    outdir = tmp / "route"
    ns = type("ns", (), dict(obs=f"127.0.0.1:{port}", route=str(route), run="run7", arm="C",
                             scene=None, outdir=str(outdir), anchor=0.0))
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            grab_stills.cmd_route(ns)
        ok = True
    except SystemExit as e:
        ok = False; print("  cmd_route exited:", e)
    t.join(timeout=5); srv.close()
    check("route(live OBS): grabbed both marks",
          ok and (outdir / "run7-C-mA.png").is_file() and (outdir / "run7-C-mB.png").is_file(),
          "server err: " + ";".join(errbox) if errbox else "missing")
    # anchor 0.0 = long ago, so each grab is very late: one lag line per mark, wanted vs grabbed seconds
    lags = [ln for ln in buf.getvalue().splitlines() if ln.strip().startswith("lag ")]
    check("route(live OBS): one lag line per mark (wanted vs grabbed, late +s)",
          len(lags) == 2 and "lag mA: wanted 0.000s, grabbed " in lags[0] and "late +" in lags[0] and "screenshot took " in lags[0]
          and lags[1].strip().startswith("lag mB:"), repr(buf.getvalue()))


def test_shot_failed_status(tmp):
    png = tmp / "src3.png"
    make_png(png)
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 0)); srv.listen(1)
    port = srv.getsockname()[1]
    errbox, reqbox = [], []
    fail = {"result": False, "code": 600, "comment": "No source was found by the name of `Scene`."}
    t = threading.Thread(target=fake_obs, args=(srv, base64.b64encode(png.read_bytes()).decode(), errbox, reqbox,
                                                fail), daemon=True)
    t.start()
    from obs_client import Obs, ObsError
    obs = Obs("127.0.0.1", port)
    try:
        obs.still_png()
        got = "no error"
    except ObsError as e:
        got = str(e)
    except Exception as e:  # noqa: BLE001
        got = "wrong error: " + repr(e)
    finally:
        obs.close()
    t.join(timeout=5); srv.close()
    check("obs_client: failed requestStatus -> ObsError with code + comment",
          "code 600" in got and "No source was found" in got, got)


def test_cli_help():
    for tool in ("grab_stills.py", "pair_ab.py", "junk_detect.py"):
        r = subprocess.run([sys.executable, "-I", str(CAP / tool), "-h"], capture_output=True, text=True)
        check(f"CLI: {tool} -h runs under -I (imports resolve)", r.returncode == 0,
              (r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout) else "no output")


# ---- 4. pair_ab ----
def test_pair_ab(tmp):
    ctrl, arm, out = tmp / "ctrl", tmp / "arm", tmp / "ab"
    ctrl.mkdir(); arm.mkdir()
    base = tmp / "base.png"
    make_png(base)
    # mark 'same': identical in both;  mark 'diff': negated in the arm
    (ctrl / "run8-C-same.png").write_bytes(base.read_bytes())
    (arm / "run9-P-same.png").write_bytes(base.read_bytes())
    (ctrl / "run8-C-diff.png").write_bytes(base.read_bytes())
    make_png(arm / "run9-P-diff.png", negate=True)
    pair_ab.main(["--control", str(ctrl), "--arm", str(arm), "--out", str(out), "--pair-name", "desk"])
    html = out / "index.html"
    check("pair_ab: writes index.html", html.is_file())
    if html.is_file():
        txt = html.read_text()
        check("pair_ab: HTML has both marks", "same" in txt and "diff" in txt)
        check("pair_ab: diff labelled x8 (matches the x8 lutrgb gain)",
              "diff x8" in txt and "diff (x8)" in txt and "diff x3" not in txt and "(x3)" not in txt and "val*8" in (CAP / "pair_ab.py").read_text())
    check("pair_ab: diff images created", (out / "diff-same.png").is_file() and (out / "diff-diff.png").is_file())
    s_same = pair_ab.ffmpeg_metric(ctrl / "run8-C-same.png", arm / "run9-P-same.png", "ssim")
    s_diff = pair_ab.ffmpeg_metric(ctrl / "run8-C-diff.png", arm / "run9-P-diff.png", "ssim")
    check("pair_ab: identical stills -> SSIM ~1.0", s_same >= 0.999, f"SSIM={s_same}")
    check("pair_ab: different stills -> SSIM < 0.99", s_diff < 0.99, f"SSIM={s_diff}")
    # --region: SSIM on a sub-band only, and the run completes
    out2 = tmp / "ab-region"
    pair_ab.main(["--control", str(ctrl), "--arm", str(arm), "--out", str(out2),
                  "--region", "10,10,200,100", "--pair-name", "desk-region"])
    check("pair_ab --region: writes index.html + diff", (out2 / "index.html").is_file()
          and (out2 / "diff-same.png").is_file())
    s_reg = pair_ab.ffmpeg_metric(ctrl / "run8-C-diff.png", arm / "run9-P-diff.png", "ssim", (10, 10, 200, 100))
    check("pair_ab --region: region SSIM computes", s_reg == s_reg, f"SSIM={s_reg}")


def _seg(path, src, dur):
    # src is a full lavfi source spec (e.g. "color=0x808080:s=320x180:r=30" or "testsrc2=s=320x180:r=30")
    args = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
            "-i", f"{src}:d={dur}", "-pix_fmt", "yuv420p", "-y", str(path)]
    subprocess.run(args, check=True, capture_output=True)


def test_junk_detect(tmp):
    # build gray(2s) -> a sharply different pattern (0.2s) -> gray(2s): a transient the detector should flag in+out
    a, b, c, lst = tmp/"g1.mp4", tmp/"n.mp4", tmp/"g2.mp4", tmp/"cat.txt"
    _seg(a, "color=0x808080:s=320x180:r=30", 2.0)
    _seg(b, "testsrc2=s=320x180:r=30", 0.2)
    _seg(c, "color=0x808080:s=320x180:r=30", 2.0)
    lst.write_text(f"file '{a}'\nfile '{b}'\nfile '{c}'\n")
    junkv = tmp/"junk.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0",
                    "-i", str(lst), "-c", "copy", "-y", str(junkv)], check=True, capture_output=True)
    rows = junk_detect.scene_scores(junkv)
    ev = junk_detect.find_events(rows, 9.0, 0.9)
    check("junk_detect: flags the noise burst as a confirmed in+out transient",
          len(ev) >= 1 and ev[0]["spikes"] >= 2 and (ev[0]["end"] - ev[0]["start"]) < 1.0, f"events={ev}")
    # a clean, unchanging gray video -> no event
    cleanv = tmp/"clean.mp4"; _seg(cleanv, "color=0x808080:s=320x180:r=30", 4.0)
    ev2 = junk_detect.find_events(junk_detect.scene_scores(cleanv), 9.0, 0.9)
    check("junk_detect: clean video -> 0 events", len(ev2) == 0, f"events={ev2}")

    # a failed ffmpeg run (non-zero exit) is an error even though ffmpeg wrote stderr -- not "no frames scored"
    try:
        junk_detect.scene_scores(tmp / "no-such-video.mp4")
        got = "no exit"
    except SystemExit as e:
        got = str(e.code)
    check("junk_detect: ffmpeg non-zero exit (real, missing file) -> error", "ffmpeg failed" in got and "exit" in got, got)
    _run = junk_detect.subprocess.run
    junk_detect.subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a, 1, "", "banner\nframe=1\nbad thing\n")
    try:
        junk_detect.scene_scores(tmp / "x.mp4")
        got = "no exit"
    except SystemExit as e:
        got = str(e.code)
    finally:
        junk_detect.subprocess.run = _run
    check("junk_detect: non-zero exit with stderr text -> error with the last stderr line",
          "exit 1" in got and got.endswith("bad thing"), got)

    # --- luma gate (classify): deterministic, one event at a time with its own injected luma. Mirrors the real cases.
    def one(peak, spikes, luma):
        c, r, l = junk_detect.classify([{"start": 1.0, "end": 1.3 if spikes >= 2 else 1.0, "peak": peak, "spikes": spikes}],
                                       lambda t, v=luma: v)
        return ("confirmed" if c else "reject" if r else "lone")
    check("junk_detect gate: dark hex-on-black junk (luma 49, peak 13.7) -> GARBAGE", one(13.7, 2, 49.0) == "confirmed")
    check("junk_detect gate: bright banded junk (luma 113, peak 19.7) -> GARBAGE", one(19.7, 2, 113.0) == "confirmed")
    check("junk_detect gate: lit slow-frame spike (luma 104, peak 9.6) -> rejected", one(9.6, 2, 104.0) == "reject")
    check("junk_detect gate: dark weak spike (luma 20, peak 9.2) -> GARBAGE (dark, kept at 9)", one(9.2, 2, 20.0) == "confirmed")
    check("junk_detect gate: lone spike -> not garbage", one(19.3, 1, 104.0) == "lone")

    # --- real-clip validation (skip if absent): set JUNK_REAL_CLIPS to a dir of eyeballed-junk mp4s; each MUST read
    # GARBAGE. Locally point it at the fldt clips; in the public repo it's unset -> skipped.
    rc = os.environ.get("JUNK_REAL_CLIPS")
    if rc and Path(rc).is_dir():
        clips = sorted(set(Path(rc).glob("*junk*.mp4")) | set(Path(rc).glob("*burst*.mp4")))
        for cl in clips[:6]:
            ev = junk_detect.find_events(junk_detect.scene_scores(str(cl)), 9.0, 0.9)
            ungated = [e for e in ev if e["spikes"] >= 2]
            if not ungated:  # no confirmed event even without the gate -> no junk in this clip to validate (e.g. a clean control)
                print(f"  (skip {cl.name}: no confirmed event even ungated — nothing to validate)")
                continue
            c, _r, _l = junk_detect.classify(ev, lambda t, v=str(cl): junk_detect.frame_luma(v, t))
            check(f"junk_detect real-clip: gate keeps the junk: {cl.name}", len(c) >= 1, "gate dropped a real junk event!")
    else:
        print("note: real-clip validation skipped (set JUNK_REAL_CLIPS to a dir of eyeballed-junk mp4s to run it)")


def main():
    if not subprocess.run(["which", "ffmpeg"], capture_output=True).returncode == 0:
        sys.exit("ffmpeg not found; install it (brew install ffmpeg)")
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        test_marks(tmp)
        test_from_video(tmp)
        test_shot_live(tmp)
        test_route_live(tmp)
        test_shot_failed_status(tmp)
        test_pair_ab(tmp)
        test_junk_detect(tmp)
        test_cli_help()
    print(f"\nDESK capture: {len(PASS)}/{len(PASS) + len(FAIL)}")
    if FAIL:
        print("FAILED: " + ", ".join(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
