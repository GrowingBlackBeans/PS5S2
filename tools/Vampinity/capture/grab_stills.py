#!/usr/bin/env python3
"""grab_stills.py: fixed-mark FULL-SIZE 1080p stills for a picture A/B.

Three modes. Stills are always saved at the source's native size (1920x1080 from OBS or a recording) as lossless
PNG, named per run / arm / mark:  <run>-<arm>-<mark>.png

  grab_stills.py shot  --obs HOST:PORT --run RUN --arm ARM --mark NAME [--outdir DIR] [--scene NAME]
      Grab ONE still from OBS right now (GetSourceScreenshot on the WebSocket, imageFormat png, native size).
      This is the call a kit's harness fires when the run reaches a mark.

  grab_stills.py route --obs HOST:PORT --route MARKS --run RUN --arm ARM [--outdir DIR] [--anchor EPOCH]
      Grab every mark in the route file from OBS, timing each grab to <anchor + seconds>. --anchor is a unix time
      (default: now = mark 0 of the clock); pass the moment the run's stop clock started.

  grab_stills.py from-video VIDEO --route MARKS --run RUN --arm ARM [--outdir DIR] [--offset S]
      Pull every mark's still from an already-recorded video at the mark seconds (ffmpeg, exact seek, native size).
      No OBS. --offset maps the run's anchor to video time (marks are seconds from the anchor; the recording starts
      at boot). This is the least fragile path and how the desk test runs.

The OBS client is a small built-in stdlib WebSocket client (obs_client.py). ffmpeg/ffprobe are used only in
from-video mode.
"""
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # so `from marks import` / `from obs_client import` work however the script is invoked
from marks import load_marks, MarksError  # noqa: E402
from obs_client import ObsError  # noqa: E402


def still_name(run, arm, mark):
    return f"{run}-{arm}-{mark}.png"


def save_png(raw, outdir, run, arm, mark):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / still_name(run, arm, mark)
    path.write_bytes(raw)
    return path


def png_size(path):
    """(w, h) from the PNG IHDR -- stdlib, no Pillow."""
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError(f"not a PNG: {path}")
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def _ffmpeg_still(video, seconds, out_path):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(video), "-ss", f"{seconds:.3f}",
           "-frames:v", "1", "-update", "1", "-y", str(out_path)]
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode or not Path(out_path).is_file():
        sys.exit(f"ffmpeg failed for {out_path} at {seconds}s:\n{done.stderr.strip()}")


def cmd_shot(a):
    from obs_client import Obs
    host, _, port = a.obs.partition(":")
    obs = Obs(host, int(port or 4455))
    try:
        raw = obs.still_png(a.scene)
    finally:
        obs.close()
    path = save_png(raw, a.outdir, a.run, a.arm, a.mark)
    w, h = png_size(path)
    print(f"saved {path} ({w}x{h})")


def cmd_route(a):
    from obs_client import Obs
    host, _, port = a.obs.partition(":")
    obs = Obs(host, int(port or 4455))
    anchor = a.anchor if a.anchor is not None else time.time()
    try:
        for name, secs, _note in load_marks(a.route):
            wait = anchor + secs - time.time()
            if wait > 0:
                time.sleep(wait)
            asked = time.time()
            raw = obs.still_png(a.scene)
            took = time.time() - asked
            path = save_png(raw, a.outdir, a.run, a.arm, name)
            w, h = png_size(path)
            print(f"mark {name} @ {secs}s -> {path} ({w}x{h})")
            # a slow OBS screenshot, or marks not in time order, makes a grab late: say by how much
            print(f"  lag {name}: wanted {secs:.3f}s, grabbed {asked - anchor:.3f}s, late {asked - anchor - secs:+.3f}s, "
                  f"screenshot took {took:.3f}s")
    finally:
        obs.close()


def cmd_from_video(a):
    if not Path(a.video).is_file():
        sys.exit(f"video not found: {a.video}")
    outdir = Path(a.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    n = 0
    for name, secs, _note in load_marks(a.route):
        vsec = secs + a.offset  # mark seconds are from the run's anchor; --offset maps anchor->video time
        if vsec < 0:
            sys.exit(f"mark {name}: video time {vsec:.3f}s < 0 (check --offset)")
        out = outdir / still_name(a.run, a.arm, name)
        _ffmpeg_still(a.video, vsec, out)
        w, h = png_size(out)
        print(f"mark {name} @ anchor+{secs}s = video {vsec:.3f}s -> {out} ({w}x{h})")
        n += 1
    print(f"{n} stills -> {outdir}")


def main(argv=None):
    p = argparse.ArgumentParser(description="fixed-mark full-size 1080p stills for a picture A/B")
    sub = p.add_subparsers(dest="mode", required=True)

    s = sub.add_parser("shot")
    s.add_argument("--obs", required=True, help="HOST:PORT of the OBS WebSocket (e.g. 127.0.0.1:4455)")
    s.add_argument("--run", required=True); s.add_argument("--arm", required=True)
    s.add_argument("--mark", required=True); s.add_argument("--scene", default=None)
    s.add_argument("--outdir", default="stills"); s.set_defaults(func=cmd_shot)

    r = sub.add_parser("route")
    r.add_argument("--obs", required=True); r.add_argument("--route", required=True)
    r.add_argument("--run", required=True); r.add_argument("--arm", required=True)
    r.add_argument("--scene", default=None); r.add_argument("--outdir", default="stills")
    r.add_argument("--anchor", type=float, default=None, help="unix time of the run's clock zero")
    r.set_defaults(func=cmd_route)

    v = sub.add_parser("from-video")
    v.add_argument("video"); v.add_argument("--route", required=True)
    v.add_argument("--run", required=True); v.add_argument("--arm", required=True)
    v.add_argument("--outdir", default="stills")
    v.add_argument("--offset", type=float, default=0.0,
                   help="seconds to add to each mark to reach video time (video time of the run's anchor)")
    v.set_defaults(func=cmd_from_video)

    a = p.parse_args(argv)
    try:
        a.func(a)
    except MarksError as e:
        sys.exit(f"marks error: {e}")
    except ObsError as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main()
