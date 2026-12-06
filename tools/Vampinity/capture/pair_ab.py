#!/usr/bin/env python3
"""pair_ab.py: a full-size A/B pairing page for one control-vs-arm pair.

For every mark present in BOTH stills sets it builds, with ffmpeg (no Pillow):
  - the control and arm stills shown side by side at full size (links to the originals);
  - a difference image (blend=difference, contrast-amplified) so any change is visible;
  - a numeric diff: SSIM (1.000 = identical) and PSNR dB (higher = closer; inf = identical).
and writes ONE local HTML (rows sorted most-different first) plus the diff PNGs into --out.

  pair_ab.py --control <dir-or-glob> --arm <dir-or-glob> --out <dir> [--marks MARKS]
             [--pair-name NAME] [--same-ssim 0.995]

Marks are matched by the `-<mark>.png` suffix of the filenames grab_stills.py writes
(<run>-<arm>-<mark>.png). With --marks, only those marks are used and the row order follows the file.
Reads only local files; no console, no network.
"""
import argparse
import re
import subprocess
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # so `from marks import` works however the script is invoked
try:
    from marks import load_marks
except ImportError:
    load_marks = None

MARK_RE = re.compile(r"-([A-Za-z0-9_]+)\.png$")


def _crop(region):
    """ffmpeg crop expr for an x,y,w,h region, or '' for the whole frame."""
    if not region:
        return ""
    x, y, w, h = region
    return f"crop={w}:{h}:{x}:{y},"


def ffmpeg_metric(ctrl, arm, metric, region=None):
    """Return the headline SSIM 'All' or PSNR 'average' as a float (inf for identical). region = (x,y,w,h) or None."""
    c = _crop(region)
    lavfi = f"[0:v]{c}setsar=1[a];[1:v]{c}setsar=1[b];[a][b]{metric}" if c else metric
    cmd = ["ffmpeg", "-hide_banner", "-i", str(ctrl), "-i", str(arm), "-lavfi", lavfi, "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    txt = out.stderr
    if metric == "ssim":
        m = re.search(r"All:(-?[0-9.]+)", txt)  # SSIM 'All' can be negative for very different frames
        return float(m.group(1)) if m else float("nan")
    m = re.search(r"average:(-?[0-9.]+|inf)", txt)
    if not m:
        return float("nan")
    return float("inf") if m.group(1) == "inf" else float(m.group(1))


def ffmpeg_diff(ctrl, arm, out_png, region=None):
    # amplify the difference FROM BLACK (x8): no difference stays black, small diffs brighten, no tint.
    c = _crop(region)
    lavfi = f"[0:v]{c}setsar=1[a];[1:v]{c}setsar=1[b];[a][b]blend=all_mode=difference,format=gbrp,lutrgb=r=val*8:g=val*8:b=val*8"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(ctrl), "-i", str(arm),
           "-lavfi", lavfi, "-frames:v", "1", "-update", "1", "-y", str(out_png)]
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode or not Path(out_png).is_file():
        sys.exit(f"ffmpeg diff failed ({ctrl} vs {arm}):\n{done.stderr.strip()}")


def index_by_mark(spec):
    """spec is a dir (use *.png inside) or a glob. Returns {mark: Path}."""
    p = Path(spec)
    files = sorted(p.glob("*.png")) if p.is_dir() else sorted(Path().glob(spec))
    out = {}
    for f in files:
        m = MARK_RE.search(f.name)
        if m:
            out[m.group(1)] = f
    return out


def rel(frm_dir, target):
    import os
    return os.path.relpath(Path(target).resolve(), Path(frm_dir).resolve())


ROW = """<tr class="{cls}">
  <td class="mark">{mark}<br><span class="verdict">{verdict}</span></td>
  <td><a href="{ctrl}"><img src="{ctrl}" loading="lazy"></a><div class="cap">control</div></td>
  <td><a href="{arm}"><img src="{arm}" loading="lazy"></a><div class="cap">arm</div></td>
  <td><a href="{diff}"><img src="{diff}" loading="lazy"></a><div class="cap">diff x8</div></td>
  <td class="num">SSIM {ssim}<br>PSNR {psnr}</td>
</tr>"""

PAGE = """<!doctype html><meta charset="utf-8"><title>A/B pairing: {name}</title>
<style>
 body{{font:14px -apple-system,system-ui,sans-serif;margin:16px;background:#111;color:#eee}}
 h1{{font-size:17px}} table{{border-collapse:collapse;width:100%}}
 td{{border-top:1px solid #333;padding:8px;vertical-align:top}}
 img{{max-width:420px;width:100%;height:auto;display:block;background:#000}}
 .mark{{font-weight:600;white-space:nowrap}} .num{{font-variant-numeric:tabular-nums;white-space:nowrap}}
 .cap{{color:#999;font-size:12px;margin-top:2px}} .verdict{{font-weight:400;font-size:12px}}
 tr.differs .verdict{{color:#ff8a65}} tr.same .verdict{{color:#8bc34a}}
 .legend{{color:#aaa;font-size:12px;margin:8px 0 16px}}
</style>
<h1>A/B pairing: {name}</h1>
<div class="legend">Rows most-different first. SSIM 1.000 = identical; PSNR in dB (inf = identical).
 Thresholds are a hint, not a verdict &mdash; judge the full-size stills by eye (click an image).
 "same" = SSIM &ge; {thr}. {n} marks.</div>
<table>
<tr><th>mark</th><th>control</th><th>arm</th><th>diff (x8)</th><th>numbers</th></tr>
{rows}
</table>
"""


def fmt(x):
    if x != x:
        return "n/a"
    return "inf" if x == float("inf") else f"{x:.4f}" if x < 100 else f"{x:.2f}"


def main(argv=None):
    p = argparse.ArgumentParser(description="full-size A/B pairing page for a control-vs-arm pair")
    p.add_argument("--control", required=True, help="dir of control stills (or a glob)")
    p.add_argument("--arm", required=True, help="dir of arm stills (or a glob)")
    p.add_argument("--out", required=True, help="output dir (HTML + diff PNGs)")
    p.add_argument("--marks", default=None, help="optional marks file to pick/order marks")
    p.add_argument("--pair-name", default=None)
    p.add_argument("--same-ssim", type=float, default=0.995)
    p.add_argument("--region", default=None,
                   help="x,y,w,h to focus SSIM/diff on a band (e.g. the far-tree strip above the castle wall)")
    a = p.parse_args(argv)
    if a.region:
        try:
            a.region = tuple(int(v) for v in a.region.split(","))
            assert len(a.region) == 4
        except (ValueError, AssertionError):
            sys.exit("--region must be x,y,w,h (four integers)")
    else:
        a.region = None

    ctrl = index_by_mark(a.control)
    arm = index_by_mark(a.arm)
    if a.marks and load_marks:
        order = [n for n, _s, _note in load_marks(a.marks)]
    else:
        order = sorted(set(ctrl) & set(arm))
    common = [m for m in order if m in ctrl and m in arm]
    if not common:
        sys.exit("no marks are present in both control and arm")

    outdir = Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)
    name = a.pair_name or f"{Path(a.control).name} vs {Path(a.arm).name}"

    rows = []
    for mark in common:
        diff_png = outdir / f"diff-{mark}.png"
        ffmpeg_diff(ctrl[mark], arm[mark], diff_png, a.region)
        ssim = ffmpeg_metric(ctrl[mark], arm[mark], "ssim", a.region)
        psnr = ffmpeg_metric(ctrl[mark], arm[mark], "psnr", a.region)
        same = ssim == ssim and ssim >= a.same_ssim
        rows.append((ssim, dict(
            cls="same" if same else "differs",
            verdict="same" if same else "DIFFERS",
            mark=escape(mark),
            ctrl=escape(rel(outdir, ctrl[mark])), arm=escape(rel(outdir, arm[mark])),
            diff=escape(diff_png.name), ssim=fmt(ssim), psnr=fmt(psnr))))
    # most-different first = lowest SSIM first (nan treated as most different)
    rows.sort(key=lambda r: (r[0] if r[0] == r[0] else -1.0))
    html = PAGE.format(name=escape(name), thr=a.same_ssim, n=len(rows),
                       rows="\n".join(ROW.format(**d) for _ssim, d in rows))
    out_html = outdir / "index.html"
    out_html.write_text(html, encoding="utf-8")
    print(f"{len(rows)} marks -> {out_html}")
    for ssim, d in rows:
        print(f"  {d['mark']:12} SSIM {d['ssim']:>7}  PSNR {d['psnr']:>7}  {d['verdict']}")


if __name__ == "__main__":
    main()
