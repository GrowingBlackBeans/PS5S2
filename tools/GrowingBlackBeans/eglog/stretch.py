#!/usr/bin/env python3
"""stretch.py: the field route's three stretches on the app clock, and the fps in each (shared by the gbb5 readers).

    walk   the scorer's field-walk window (probes.marks: 8 s after line 46 to line 92)
    load   line 92 (the black) to the start of the after-the-black window
    after  the scorer's after-the-black window (70 s after the load's low point to script_done + 10 s)

Imported by uploads.py and threadcpu.py (8 Dec 2026, a186-gbb5's instruments). Reads only; no output of its own.
"""

import os
import pathlib
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probes  # noqa: E402

NAMES = ("walk", "load", "after")


def stretches(rundir, assume_field=True):
    """{name: (start, end)} on the app clock, a stretch missing where the route's marks are; plus 'guest_start'."""
    d = pathlib.Path(rundir)
    m = probes.marks(d, assume_field=assume_field)
    out = {}
    if m.get("walk"):
        out["walk"] = m["walk"]
    if m.get("black") and m.get("after"):
        out["load"] = (m["black"][0], m["after"][0])
    if m.get("after"):
        out["after"] = m["after"]
    el = probes._read(d, "eden_log.txt").split("\n")
    out["guest_start"] = next((float(g.group(1)) for line in el[:3000] if (g := probes.GUEST_START.match(line))), 0.0)
    return out


def which(t, spans):
    """The stretch that holds time t, or None."""
    for name in NAMES:
        s = spans.get(name)
        if s and s[0] <= t < s[1]:
            return name
    return None


def fps_by_stretch(rundir, spans):
    """The median of eglog's 5 s windows' fps in each stretch (None where eglog can't read the run)."""
    try:
        import eglog
        ws = eglog.load(str(rundir)).windows
    except Exception:
        return {n: None for n in NAMES}
    out = {}
    for n in NAMES:
        s = spans.get(n)
        f = [w.fps for w in ws if s and w.fps and s[0] <= w.t <= s[1]]
        out[n] = round(st.median(f), 2) if f else None
    return out
