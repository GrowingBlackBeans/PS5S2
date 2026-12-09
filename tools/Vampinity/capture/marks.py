#!/usr/bin/env python3
"""marks.py: the fixed-mark route file, shared by grab_stills.py and pair_ab.py.

A marks file lists the scene marks a 6a/network picture run captures. One mark per line:

    <name>  <seconds>  [# note]

`name` is a short slug (letters, digits or _), used in the still filename. `seconds` is the time of
the mark measured from the run's anchor (the stop clock / section start the kit uses). Blank lines and
lines starting with `#` are ignored. Example (marks-6a.example.txt):

    distant   3.0    # distant fence/trees  -> MAX_RESOLUTION upscale softness
    foliage   8.0    # leaves and plants    -> RADV_MESH_COMPUTE
    fog      15.0    # bright/foggy exposure -> VISUAL_WORKAROUND
    matrix   30.0    # lit scene            -> TENSOR / NET matrix path
    upscale  45.0    # upscaler-stress

This module only parses; it never touches the network or a console.
"""
import re
from pathlib import Path

_NAME = re.compile(r"^[A-Za-z0-9_]+$")  # no '-': the still name is <run>-<arm>-<mark>.png, '-' is the field sep


class MarksError(ValueError):
    pass


def load_marks(path):
    """Return [(name, seconds, note), ...] in file order. Raises MarksError on a bad line."""
    path = Path(path)
    if not path.is_file():
        raise MarksError(f"marks file not found: {path}")
    out, seen = [], set()
    for lineno, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        body, _, note = line.partition("#")
        parts = body.split()
        if len(parts) < 2:
            raise MarksError(f"{path}:{lineno}: need '<name> <seconds>', got: {raw!r}")
        name, secs = parts[0], parts[1]
        if not _NAME.match(name):
            raise MarksError(f"{path}:{lineno}: bad mark name {name!r} (use letters/digits/_)")
        if name in seen:
            raise MarksError(f"{path}:{lineno}: duplicate mark name {name!r}")
        try:
            seconds = float(secs)
        except ValueError:
            raise MarksError(f"{path}:{lineno}: seconds not a number: {secs!r}")
        if seconds < 0:
            raise MarksError(f"{path}:{lineno}: seconds must be >= 0, got {seconds}")
        seen.add(name)
        out.append((name, seconds, note.strip()))
    if not out:
        raise MarksError(f"{path}: no marks found")
    return out


if __name__ == "__main__":
    import sys
    for name, secs, note in load_marks(sys.argv[1]):
        print(f"{name}\t{secs}\t{note}")
