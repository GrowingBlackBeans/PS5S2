#!/usr/bin/env python3
"""junk_detect.py: find the full-screen garbage frame(s) in a field-load recording.

The artefact (T191, ~1 in 3 field loads): a few frames of full-screen garbage a second or two after Hyrule Field
loads -- pale grey with yellow-green/red bands and blocks, or near-black with scattered hexagon patches of town.
It lasts ~0.1-0.88 s, so it is a short TRANSIENT: the picture jumps into garbage and back within <1 s.

Global per-frame colour/brightness/sharpness stats do NOT separate it from a normal field frame (measured: the junk
averages out to ordinary numbers). What stands out is the TEMPORAL jump, so this uses ffmpeg's scene-change score
(`scdet`): the junk makes a spike going in and another coming out, both well above the load's own black<->picture
transition. Calibrated on the 2 Dec flad/fldt clips (notes/fix-clips/2026-12-02-evening):
  junk spikes  s2 ~16-20, s1 (subtle, on black) ~10-14;  clean load (s3, no junk) max ~7.9.
Default threshold 9.0 sits between; raw recordings (no overlay/name-card) should give an even cleaner margin.
The threshold is per capture SOURCE: it was calibrated on those three clips only, and the scene score depends on the
capture's frame rate (the PS5 recordings are 59.94 fps; an OBS capture at 20 fps, as before 18 Nov, scores
differently). Re-calibrate on clean loads from a new source before trusting 9.0 there.

  junk_detect.py VIDEO [--window START:DUR] [--threshold 9.0] [--pair-gap 0.9] [--dump]
      Scans the window (default: whole file) frame by frame, reports garbage EVENTS (a spike, plus any further
      spikes within --pair-gap merged in -- the junk's in+out). Exit 2 if any event is found, 0 if none, 1 on error.
      --dump prints every frame's score. Reads only the file; no console, no network.
"""
import argparse
import re
import subprocess
import sys


def scene_scores(video, start=None, dur=None):
    """Return [(time_s, score), ...] from ffmpeg scdet, time in the FILE's own seconds."""
    cmd = ["ffmpeg", "-nostdin", "-hide_banner"]
    if start is not None:
        cmd += ["-ss", f"{start}"]
    if dur is not None:
        cmd += ["-t", f"{dur}"]
    cmd += ["-i", str(video), "-vf", "scdet=threshold=0,metadata=print", "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:      # ffmpeg always writes stderr, so a failed run is told by the exit code alone
        lines = out.stderr.strip().splitlines()
        sys.exit(f"ffmpeg failed on {video} (exit {out.returncode}): {lines[-1] if lines else 'no message'}")
    base = start or 0.0
    rows, t = [], None
    for line in out.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            t = float(m.group(1))
            continue
        m = re.search(r"scd\.score[=:]\s*([0-9.]+)", line)
        if m and t is not None:
            rows.append((base + t, float(m.group(1))))
            t = None
    return rows


def find_events(rows, threshold, pair_gap):
    """Group flagged frames (score>=threshold) within pair_gap seconds into one event."""
    flags = [(t, s) for t, s in rows if s >= threshold]
    events = []
    for t, s in flags:
        if events and t - events[-1]["end"] <= pair_gap:
            e = events[-1]
            e["end"] = t
            e["spikes"] += 1
            e["peak"] = max(e["peak"], s)
        else:
            events.append({"start": t, "end": t, "peak": s, "spikes": 1})
    return events


def classify(events, luma_fn, lit_luma=70.0, lit_peak=12.0):
    """Split events into (confirmed garbage, lit-scene rejects, lone spikes). `luma_fn(t)` returns a frame's mean luma.
    An in+out pair counts as garbage unless it is a LIT scene (luma > lit_luma) with only a weak peak (< lit_peak) —
    that is a couple of slow gameplay frames, not garbage. Validated so it still keeps real junk: a dark hex-on-black
    burst (luma ~49, peak ~13.7) and a bright banded burst (luma ~113, peak ~19.7) both stay confirmed."""
    confirmed, lit_reject, lone = [], [], []
    for e in events:
        if e["spikes"] < 2:
            lone.append(e)
            continue
        luma = luma_fn((e["start"] + e["end"]) / 2.0)
        e["luma"] = luma
        if luma is not None and luma > lit_luma and e["peak"] < lit_peak:
            lit_reject.append(e)
        else:
            confirmed.append(e)
    return confirmed, lit_reject, lone


def frame_luma(video, t):
    """Mean luma (0-255) of the frame at time t. The real junk is dark (near-black load) or a hard-banded burst;
    a bright, lit gameplay frame that only just clears the scene-score threshold is a slow frame, not garbage."""
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-ss", f"{t:.3f}", "-i", str(video),
           "-frames:v", "1", "-vf", "signalstats,metadata=print", "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    m = re.search(r"signalstats\.YAVG[=:]\s*([0-9.]+)", out.stderr)
    return float(m.group(1)) if m else None


def main(argv=None):
    p = argparse.ArgumentParser(description="detect the field-load full-screen garbage frame(s)")
    p.add_argument("video")
    p.add_argument("--window", default=None, help="START:DUR in file seconds (default: whole file)")
    p.add_argument("--threshold", type=float, default=9.0, help="scene-score flag level (calibrated ~9)")
    p.add_argument("--pair-gap", type=float, default=0.9, help="merge spikes within this many seconds (junk in+out)")
    p.add_argument("--dump", action="store_true", help="print every frame's score")
    p.add_argument("--lit-luma", type=float, default=70.0,
                   help="a candidate whose own frame is brighter than this is a LIT scene, not the load black")
    p.add_argument("--lit-peak", type=float, default=12.0,
                   help="a lit-scene candidate must score at least this to count (else it's a slow frame, not garbage)")
    a = p.parse_args(argv)

    start = dur = None
    if a.window:
        try:
            s, d = a.window.split(":")
            start, dur = float(s), float(d)
        except ValueError:
            sys.exit("--window must be START:DUR, e.g. 180:40")

    rows = scene_scores(a.video, start, dur)
    if not rows:
        sys.exit("no frames scored (bad window or unreadable video)")
    if a.dump:
        for t, s in rows:
            print(f"{t:8.3f}  {s:7.3f}")

    events = find_events(rows, a.threshold, a.pair_gap)
    peak_overall = max(s for _t, s in rows)
    # Classify each event:
    #  - lone spike (1): a legit sharp black->picture return, not garbage.
    #  - in+out pair (>=2) in a LIT scene with only a weak peak: a couple of slow gameplay frames, NOT garbage.
    #  - in+out pair that is dark (load black) OR a strong peak: real garbage.
    confirmed, lit_reject, lone = classify(events, lambda t: frame_luma(a.video, t), a.lit_luma, a.lit_peak)
    print(f"{a.video}: {len(confirmed)} garbage event(s) confirmed, {len(lit_reject)} bright-scene spike(s) rejected, "
          f"{len(lone)} lone spike(s)  (threshold {a.threshold}, peak score seen {peak_overall:.2f})")
    for e in confirmed:
        lu = f"{e['luma']:.0f}" if e.get("luma") is not None else "?"
        print(f"  GARBAGE {e['start']:8.3f}-{e['end']:8.3f} s  span {e['end']-e['start']:.2f}s  peak {e['peak']:.1f}  luma {lu}")
    for e in lit_reject:
        print(f"  reject  {e['start']:8.3f} s  peak {e['peak']:.1f}  luma {e['luma']:.0f}  (lit scene + weak peak — slow frame, not garbage)")
    for e in lone:
        print(f"  lone    {e['start']:8.3f} s  peak {e['peak']:.1f}  (single spike — verify vs the legit picture-return)")
    sys.exit(2 if confirmed else 0)


if __name__ == "__main__":
    main()
