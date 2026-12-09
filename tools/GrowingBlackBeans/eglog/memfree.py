#!/usr/bin/env python3
"""memfree.py: the largest free block of the GPU pool, read from the driver's own line.

    memfree.py show  RUNDIR [RUNDIR ...]   per run: the low after the load, when, and the pool split
    memfree.py check RUNDIR [RUNDIR ...]   the same, beside the emulator's census, to compare them
    memfree.py windows RUNDIR              every reading in one run, in order

Options: --load-line N (default 92)  --whole (ignore the load marker, read the whole log)
         --json (one JSON object on stdout instead of the table)

Why (16 Nov 2026). The number that says how close a start came to the memory wall is the **largest
free block**, not the total free. Two lines in the same stderr.log carry it:

  - `EDEN_MEM_CENSUS ... largest=` — the emulator's own census, every 2 s. This is what Vampinity's
    `tools/Vampinity/anatomy/memmap.py` reads. **91 of 1,324 packed runs carry it** (LOGS.md's count).
  - `RADV_PS5_MEMORY ... available_mib=` — the driver's own accounting. **1,160 of 1,324 carry it.**
    (Counts as LOGS.md gives them; an earlier count, 80 of 1,332 and 1,149, was taken over a different set of folders.)

So the column exists in 87% of the archive and was readable in 7% of it. This tool reads the second
line, which is the only reason it exists. It is not a replacement for `memmap.py`: that one says *who
is holding the memory* (the holder table), and this one only says *how much contiguous room is left*.

**Read `available_mib` carefully.** It is the largest free block, not the total free. The emulator's
own source says so (`headless/performance.cpp`). We read it as the total on 15 Nov 2026 and published
a wrong conclusion twice in one day before Vampinity caught it.

**The two lines are not the same measurement and will not print the same number.** `check` is there to
measure how they differ on the runs that carry both, rather than assuming. See LOGS.md for what the
comparison found.

**The two lines are also on two different clocks, which cost an hour to notice.** In the same
stderr.log:

  - `EDEN_MEM_CENSUS t_s=` is on the **script clock**, the one the `EDEN_TEST ... at=` marks use;
  - `RADV_PS5_MEMORY t_s=` is on the **app clock**, the one `eden_log.txt`'s `[ seconds]` use.

The offset is the `EDEN_GUEST_START` stamp in `eden_log.txt` (40.2 s in run1590, 10.6 s in run1637),
so a census and a driver reading with the same `t_s` are about forty seconds apart. This tool reads
`EDEN_GUEST_START` and reports every time on the **app clock**, converting the census. (`memmap.py`'s
docstring says its times are app seconds; for the census line they are script seconds.)

The load marker is the route script's `wait_met line=N` in the same stderr.log, found by line position
exactly as `memmap.py` finds it, so the cut itself needs no clock. Without `--whole`, readings before
that marker are left out: the load-in is not play, and its numbers are not comparable.
"""

import argparse
import glob
import gzip
import json
import os
import re
import statistics as st
import sys

RADV = re.compile(
    r"^RADV_PS5_MEMORY t_s=(\d+) pool_mib=(\d+) available_mib=(\d+) "
    r"driver_mib=(\d+) retired_mib=(\d+)"
)
CENSUS = re.compile(
    r"^EDEN_MEM_CENSUS n=(\d+) why=(\S+) t_s=([\d.]+) largest=(\d+) low=(\d+)"
)


GUEST_START = re.compile(r"^\[ *([0-9.]+)\].*EDEN_GUEST_START")


def guest_start(rundir):
    """The app-clock second at which the script clock starts, from eden_log.txt.

    Returns None when there is no eden_log or no EDEN_GUEST_START line, in which case census times
    cannot be put on the app clock and are reported as script seconds.
    """
    for pat in ("eden_log.txt.gz", "eden_log.txt",
                os.path.join("**", "eden_log.txt.gz"), os.path.join("**", "eden_log.txt")):
        hits = sorted(glob.glob(os.path.join(rundir, pat), recursive=True))
        if not hits:
            continue
        for line in read_text(hits[0]).split("\n"):
            m = GUEST_START.match(line)
            if m:
                return float(m.group(1))
    return None


def stderr_of(rundir):
    """The stderr log of a run folder: packed (.gz) or raw, at the top or one level down."""
    for pat in ("stderr.log.gz", "stderr.log",
                os.path.join("**", "stderr.log.gz"), os.path.join("**", "stderr.log")):
        hits = sorted(glob.glob(os.path.join(rundir, pat), recursive=True))
        if hits:
            return hits[0]
    return None


def read_text(path):
    if path.endswith(".gz"):
        with gzip.open(path, "rt", errors="replace") as f:
            return f.read()
    with open(path, errors="replace") as f:
        return f.read()


def readings(rundir, load_line=92, whole=False):
    """Return (name, radv, census, after) for one run folder.

    radv/census are lists of dicts in file order. `after` is the index in each list at which the
    load marker was passed; readings before it are kept so `windows` can show them, and left out of
    every figure unless --whole.
    """
    path = stderr_of(rundir)
    name = os.path.basename(os.path.abspath(rundir))
    if path is None:
        return {"run": name, "error": "no stderr log in this folder"}
    marker = "wait_met line=%d" % load_line
    text = read_text(path)
    if marker not in text:
        # A start that crashed in the load: the console keeps its log as crash-<stamp>-stderr.log and the
        # stderr.log beside it can be the next boot's. Read the newest crash copy that holds the marker
        # (a folder can also carry an earlier start's crash copy, which is older, 21 Nov 2026).
        for c in sorted(glob.glob(os.path.join(rundir, "crash-*-stderr.log")), reverse=True):
            t = read_text(c)
            if marker in t:
                path, text = c, t
                break
    radv, census, mark_at = [], [], None
    for i, line in enumerate(text.split("\n")):
        if mark_at is None and marker in line:
            mark_at = i
        m = RADV.match(line)
        if m:
            radv.append({"line": i, "t_s": int(m.group(1)), "pool_mib": int(m.group(2)),
                         "available_mib": int(m.group(3)), "driver_mib": int(m.group(4)),
                         "retired_mib": int(m.group(5))})
            continue
        m = CENSUS.match(line)
        if m:
            census.append({"line": i, "n": int(m.group(1)), "why": m.group(2),
                           "script_t_s": float(m.group(3)), "largest": int(m.group(4)),
                           "low": int(m.group(5))})
    gs = guest_start(rundir)
    for c in census:
        c["t_s"] = None if gs is None else round(c["script_t_s"] + gs, 1)
    out = {"run": name, "stderr": os.path.basename(path), "load_line": load_line,
           "guest_start_s": gs, "clock": "app" if gs is not None else "script (no EDEN_GUEST_START)",
           "load_marker_found": mark_at is not None, "radv_lines": len(radv),
           "census_lines": len(census), "load_marker_line": mark_at}
    cut = -1 if whole else (mark_at if mark_at is not None else None)
    if cut is None:
        out["error"] = "the load marker (%s) is not in this log; use --whole to read it anyway" % marker
        return out
    # At the black (21 Nov 2026): the last driver reading printed before the load marker, in log order.
    # The driver line, not the census: the census prints only when something triggers it, so its last
    # value before the marker can be ~100 s old (runWF3: 2,368 from the first area change, against the
    # driver's 1,030 a second before the black). This is the M1 batch's "largest free block at the black".
    if mark_at is not None:
        before = [r for r in radv if r["line"] < mark_at]
        out["at_black"] = ({"available_mib": before[-1]["available_mib"], "t_s": before[-1]["t_s"]}
                           if before else None)
    out["radv"] = [r for r in radv if r["line"] > cut]
    out["census"] = [c for c in census if c["line"] > cut]
    return out


def summarise(r):
    """The row: the low after the load, when it happened, and the state at that moment."""
    if "error" in r:
        return r
    rows = r.get("radv") or []
    out = {k: r[k] for k in ("run", "stderr", "radv_lines", "census_lines", "load_marker_found",
                             "guest_start_s", "clock")}
    out["at_black"] = r.get("at_black")
    out["after_load_readings"] = len(rows)
    if not rows:
        out["low"] = None
        return out
    low = min(rows, key=lambda x: (x["available_mib"], x["t_s"]))
    vals = sorted(x["available_mib"] for x in rows)
    out["pool_mib"] = rows[0]["pool_mib"]
    out["low"] = {"available_mib": low["available_mib"], "t_s": low["t_s"],
                  "driver_mib": low["driver_mib"], "retired_mib": low["retired_mib"]}
    out["median_mib"] = st.median(vals)   # review of #92: the true median (was the upper middle for an even count)
    out["last_mib"] = rows[-1]["available_mib"]
    cens = r.get("census") or []
    if cens:
        c = min(cens, key=lambda x: (x["largest"], x["script_t_s"]))
        out["census_low"] = {"largest": c["largest"], "low": c["low"],
                             "t_s": c["t_s"], "script_t_s": c["script_t_s"], "why": c["why"]}
        out["gap_mib"] = c["largest"] - low["available_mib"]
        out["low_apart_s"] = (None if c["t_s"] is None
                              else round(c["t_s"] - low["t_s"], 1))
        pairs = pair(rows, cens)
        out["pairs"] = len(pairs)
        if pairs:
            d = sorted(p["census_minus_driver"] for p in pairs)
            out["paired_diff_mib"] = {"min": d[0], "p25": d[len(d) // 4],
                                      "median": st.median(d), "p75": d[(3 * len(d)) // 4],
                                      "max": d[-1]}
            out["paired_both_under_64"] = sum(
                1 for p in pairs if p["driver"] < 64 and p["census"] < 64)
    return out


def pair(radv, census, tol_s=3.0):
    """Match each driver reading to the census nearest in time, on the app clock.

    Only pairs within tol_s count: the driver prints every ~10 s and the census every ~2 s, so a
    loose tolerance would pair readings taken either side of a cliff and invent a disagreement.
    """
    out = []
    cens = [c for c in census if c["t_s"] is not None]
    if not cens:
        return out
    for x in radv:
        c = min(cens, key=lambda c: abs(c["t_s"] - x["t_s"]))
        gap = abs(c["t_s"] - x["t_s"])
        if gap <= tol_s:
            out.append({"t_s": x["t_s"], "apart_s": round(gap, 1),
                        "driver": x["available_mib"], "census": c["largest"],
                        "census_minus_driver": c["largest"] - x["available_mib"],
                        "why": c["why"]})
    return out


def main(argv):
    ap = argparse.ArgumentParser(prog="memfree.py", add_help=True,
                                 description="largest free block of the GPU pool, from RADV_PS5_MEMORY")
    ap.add_argument("cmd", choices=("show", "check", "windows"))
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--load-line", type=int, default=92)
    ap.add_argument("--whole", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    got = [readings(r, a.load_line, a.whole) for r in a.runs]

    if a.cmd == "windows":
        r = got[0]
        if a.json:
            print(json.dumps(r, indent=1))
            return 0
        if "error" in r:
            print(r["run"], "|", r["error"])
            return 1
        print("# times are app seconds; EDEN_GUEST_START = %s" % r["guest_start_s"])
        print("%-8s %10s %10s %10s   %s" % ("t_s", "available", "driver", "retired",
                                            "census largest (why, s apart)"))
        pairs = {p["t_s"]: p for p in pair(r["radv"], r["census"])}
        for x in r["radv"]:
            p = pairs.get(x["t_s"])
            print("%-8d %10d %10d %10d   %s" % (
                x["t_s"], x["available_mib"], x["driver_mib"], x["retired_mib"],
                "" if p is None else "%d (%s, %+.1fs)" % (p["census"], p["why"], p["apart_s"])))
        return 0

    rows = [summarise(r) for r in got]
    if a.json:
        print(json.dumps({"runs": rows}, indent=1))
        return 0

    if a.cmd == "show":
        print("run | at the black (t_s) | readings after the load | low available_mib (t_s) | median | last "
              "| driver at the low")
        for s in rows:
            if "error" in s:
                print(s["run"], "|", s["error"]); continue
            ab = s.get("at_black")
            ab_txt = "-" if not ab else "%d (t_s=%d)" % (ab["available_mib"], ab["t_s"])
            if not s["low"]:
                print(s["run"], "|", ab_txt, "| no reading after the load"); continue
            print("%s | %s | %d | %d (t_s=%d) | %g | %d | %d" % (
                s["run"], ab_txt, s["after_load_readings"], s["low"]["available_mib"], s["low"]["t_s"],
                s["median_mib"], s["last_mib"], s["low"]["driver_mib"]))
        return 0

    # check: the two readers side by side on the runs that carry both
    print("run | driver low | census low | low-to-low | paired | median diff | both<64")
    both = []
    for s in rows:
        if "error" in s:
            print(s["run"], "|", s["error"]); continue
        if not s["low"]:
            print(s["run"], "| no reading after the load"); continue
        if "census_low" not in s:
            print("%s | %d | - | - | - | - | -" % (s["run"], s["low"]["available_mib"])); continue
        both.append(s)
        pd = s.get("paired_diff_mib")
        print("%s | %d | %d | %+d | %d | %s | %s/%s" % (
            s["run"], s["low"]["available_mib"], s["census_low"]["largest"], s["gap_mib"],
            s.get("pairs", 0), "-" if pd is None else "%+g" % pd["median"],
            s.get("paired_both_under_64", "-"), s.get("pairs", 0)))
    if both:
        gaps = sorted(s["gap_mib"] for s in both)
        agree = sum(1 for s in both if abs(s["gap_mib"]) <= 64)
        print("\n%d runs carry both." % len(both))
        print("low against low, census - driver: min %+d, median %+g, max %+d; "
              "%d of %d within 64 MiB" % (gaps[0], st.median(gaps), gaps[-1], agree, len(both)))
        allp = [p for s in both for p in [s.get("paired_diff_mib")] if p]
        if allp:
            meds = sorted(p["median"] for p in allp)
            print("per-run median of the paired differences: min %+g, median %+g, max %+g"
                  % (meds[0], st.median(meds), meds[-1]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
