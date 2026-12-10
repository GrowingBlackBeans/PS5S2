#!/usr/bin/env python3
"""tl_read.py (Ocarina PS5 lane, 8 Dec 2026): reads GrowingBlackBeans 0923's timeline file (GBBTL1), the
gbb-timeline-<pid>.bin that tr1's way back pulls into tr1/timeline/ (a .bin.gz is read too). Mac only, reads only;
NOT part of any kit fence.

The layout is taken from the writer, t191bsqwt-core src/video_core/gbb_trace.h (WriteTimeline / Record / Present):
  8 bytes "GBBTL1\\0\\0", then 4 x u64 little-endian {n, first_present_ns, window_start_ns, window_end_ns}, then n events
  of 24 bytes: u64 ns, u32 type_tid (type in the low 8 bits, thread index above), u32 a, u64 b.
  Types: 1 PresentBegin (a present no., b fence id<<32|value, ns = begin), 2 PresentWaited (a present no., b = wait ns,
  ns = after the waits), 3 PresentEnd (a present no., ns = after pacing), 4 FrontWait (a drain site, b start, ns end),
  5 BackBusy (a ring words, b start, ns end), 6 GuestIncr (a syncpoint, b value), 7 FencePop (a fences, b start of the
  host wait, ns end), 8 Pipeline (a 0 graphics / 1 compute, b start, ns end).
  All hooks use one clock (Common::g_wall_clock; gpu_split's WaitClockNs is the same call).
What the writer does NOT do, and this reader says so:
  - no ring wrap: the buffer holds 1,048,576 events; later ones are DROPPED (not written over), so a full file ends early;
  - no GPU events: GpuBusy (EDEN_GPU_TIME) feeds only the EDEN_GBB_VITALS lines, never the timeline;
  - slots are claimed with fetch_add before they are written, and the ring is `new Event[]` (not zeroed), so a slot claimed
    just as recording stopped may hold junk: events with an unknown type or a time far outside the window are counted
    and left out.
A frame = from one PresentBegin to the next (present thread). Span events are cut at frame edges and summed per frame.
Back busy (the back thread recording) and the front's waits run on other threads, so the shares do not add up to 100%.

  python3 -I -B tl_read.py FILE_OR_DIR... [--stdout]
    writes <file>.txt next to each .bin (unless --stdout); exit 0 = all read, 1 = a file is not a usable GBBTL1, 2 = usage
"""
import bisect
import gzip
import math
import struct
import sys
from pathlib import Path

MAGIC = b"GBBTL1\0\0"
HDR = struct.Struct("<8s4Q")
EV = struct.Struct("<QIIQ")
CAPACITY = 1 << 20
NAMES = {1: "PresentBegin", 2: "PresentWaited", 3: "PresentEnd", 4: "FrontWait", 5: "BackBusy", 6: "GuestIncr",
         7: "FencePop", 8: "Pipeline"}
SPANS = {4: "front_wait", 5: "back_busy", 7: "fence_pop", 8: "pipeline"}
MARGIN_NS = 60 * 10**9      # an event more than 60 s outside the window is junk
MAX_SPAN_NS = 10 * 10**9    # a span longer than 10 s is junk


def pct(vals, p):
    if not vals:
        return None
    s = sorted(vals)
    return s[max(0, math.ceil(p / 100.0 * len(s)) - 1)]


def med(vals):
    if not vals:
        return None
    s = sorted(vals)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2.0


def f(v, nd=1):
    return "-" if v is None else ("%.*f" % (nd, v))


def parse(data):
    """-> dict with header, events (list of tuples type, tid, a, b, ns), notes; raises ValueError if unusable"""
    if len(data) < HDR.size:
        raise ValueError("shorter than the 40-byte header (%d bytes)" % len(data))
    magic, n, first, ws, we = HDR.unpack_from(data, 0)
    if magic != MAGIC:
        raise ValueError("no GBBTL1 magic")
    notes = []
    have = (len(data) - HDR.size) // EV.size
    if have < n:
        notes.append("TRUNCATED: the header says %d events, the file holds %d" % (n, have))
        n = have
    elif len(data) != HDR.size + n * EV.size:
        notes.append("the file has %d bytes after the %d events (ignored)" % (len(data) - HDR.size - n * EV.size, n))
    if n >= CAPACITY:
        notes.append("RING FULL: %d events = the writer's capacity; it DROPS later events (no wrap), so the window's "
                     "last part is missing (the eden_log line 'EDEN_GBB_TIMELINE: ... (N dropped)' says how many)" % n)
    lo, hi = ws - MARGIN_NS, (we if we else ws) + MARGIN_NS
    evs, junk = [], 0
    for ns, tt, a, b in EV.iter_unpack(data[HDR.size:HDR.size + n * EV.size]):
        t = tt & 0xff
        if t not in NAMES or not (lo <= ns <= hi):
            junk += 1
            continue
        if t in SPANS and (b > ns or ns - b > MAX_SPAN_NS):
            junk += 1
            continue
        evs.append((t, tt >> 8, a, b, ns))
    if junk:
        notes.append("%d slot(s) left out as junk (unknown type, time > 60 s outside the window, or a bad span): "
                     "claimed but not written when recording stopped" % junk)
    return {"n": n, "first": first, "ws": ws, "we": we, "events": evs, "junk": junk, "notes": notes}


def frames_of(p):
    evs = p["events"]
    begin, waited, end = {}, {}, {}
    for t, tid, a, b, ns in evs:
        if t == 1:
            begin.setdefault(a, (ns, tid))
        elif t == 2:
            waited.setdefault(a, (b, ns))
        elif t == 3:
            end.setdefault(a, ns)
    order = sorted(begin.items(), key=lambda kv: kv[1][0])
    edges = [v[0] for _, v in order]
    fr = []
    for i in range(len(order) - 1):
        num = order[i][0]
        w = waited.get(num)
        e = end.get(num)
        fr.append({"present": num, "t0": edges[i], "frame": edges[i + 1] - edges[i],
                   "present_wait": w[0] if w else None,
                   "pace": (e - w[1]) if (w and e is not None and e >= w[1]) else None,
                   "front_wait": 0, "front_waits": 0, "back_busy": 0, "ring_words": 0, "fence_pop": 0,
                   "pipeline": 0, "pipelines": 0, "guest_incr": 0})
    if not fr:
        return fr, {}
    threads = {}
    for t, tid, a, b, ns in evs:
        threads.setdefault(tid, {}).setdefault(NAMES[t], 0)
        threads[tid][NAMES[t]] += 1
        if t == 6:
            i = bisect.bisect_right(edges, ns) - 1
            if 0 <= i < len(fr):
                fr[i]["guest_incr"] += 1
            continue
        if t not in SPANS:
            continue
        key = SPANS[t]
        s, e = b, ns
        i = max(0, bisect.bisect_right(edges, s) - 1)
        first = True
        while i < len(fr) and edges[i] < e:
            ov = min(e, edges[i + 1]) - max(s, edges[i])
            if ov > 0:
                fr[i][key] += ov
                if first:   # the count and the words go to the frame the span starts in
                    if t == 4:
                        fr[i]["front_waits"] += 1
                    elif t == 5:
                        fr[i]["ring_words"] += a
                    elif t == 8:
                        fr[i]["pipelines"] += 1
                    first = False
            i += 1
    return fr, threads


MS = 1e6
COLS = [("frame", "frame time"), ("present_wait", "present wait (fence)"), ("pace", "present pacing"),
        ("front_wait", "front waits on the back"), ("back_busy", "back recording (busy)"),
        ("fence_pop", "fence pop waits"), ("pipeline", "shader builds")]


def report(path, p, fr, threads):
    L = []
    L.append("tl_read.py: %s" % path.name)
    L.append("header: %d events; window %.1f s from the first present, %.1f s long"
             % (p["n"], (p["ws"] - p["first"]) / 1e9 if p["first"] else float("nan"),
                (p["we"] - p["ws"]) / 1e9 if p["we"] else float("nan")))
    for nline in p["notes"]:
        L.append("NOTE: " + nline)
    L.append("NOTE: no GPU events in a GBBTL1 file (GPU busy is only in the EDEN_GBB_VITALS lines of eden_log)")
    if not fr:
        L.append("NO FRAMES: fewer than two PresentBegin events")
        return L
    span = fr[-1]["t0"] + fr[-1]["frame"] - fr[0]["t0"]
    L.append("frames: %d (presents %d to %d), %.2f s, %.2f fps" % (len(fr), fr[0]["present"], fr[-1]["present"],
                                                                   span / 1e9, len(fr) / (span / 1e9)))
    L.append("")
    L.append("per frame, ms              median     p90     max")
    for k, lab in COLS:
        vals = [x[k] / MS for x in fr if x[k] is not None]
        L.append("  %-24s %7s %7s %7s" % (lab, f(med(vals), 2), f(pct(vals, 90), 2), f(max(vals) if vals else None, 2)))
    for k, lab in (("front_waits", "front waits (count)"), ("ring_words", "ring words"), ("pipelines", "shaders built"),
                   ("guest_incr", "guest syncpoint incr")):
        vals = [x[k] for x in fr]
        L.append("  %-24s %7s %7s %7s" % (lab, f(med(vals), 0), f(pct(vals, 90), 0), f(max(vals), 0)))
    L.append("")
    L.append("share of frame time (%.2f s; each on its own thread, so these do not add up to 100%%):" % (span / 1e9))
    for k, lab in COLS[1:]:
        tot = sum(x[k] for x in fr if x[k] is not None)
        L.append("  %-24s %6.1f%%  (%.1f ms)" % (lab, 100.0 * tot / span, tot / MS))
    L.append("")
    L.append("worst 5 frames (ms): present | frame | present wait | pacing | front wait (n) | back busy | fence pop | shaders (n)")
    for x in sorted(fr, key=lambda x: -x["frame"])[:5]:
        L.append("  #%d at %.2f s | %.1f | %s | %s | %.1f (%d) | %.1f | %.1f | %.1f (%d)"
                 % (x["present"], (x["t0"] - fr[0]["t0"]) / 1e9, x["frame"] / MS,
                    f(None if x["present_wait"] is None else x["present_wait"] / MS),
                    f(None if x["pace"] is None else x["pace"] / MS), x["front_wait"] / MS, x["front_waits"],
                    x["back_busy"] / MS, x["fence_pop"] / MS, x["pipeline"] / MS, x["pipelines"]))
    L.append("")
    L.append("threads (index: events):")
    for tid in sorted(threads):
        L.append("  %d: %s" % (tid, ", ".join("%s %d" % kv for kv in sorted(threads[tid].items()))))
    return L


def read_file(path):
    raw = path.read_bytes()
    p = parse(gzip.decompress(raw) if path.suffix == ".gz" else raw)
    fr, threads = frames_of(p)
    return p, fr, threads, report(path, p, fr, threads)


def main(argv):
    args = [a for a in argv if a != "--stdout"]
    if not args or any(a.startswith("-") for a in args):
        print(__doc__)
        return 2
    files = []
    for a in args:
        q = Path(a)
        files += sorted(q.glob("gbb-timeline-*.bin*")) if q.is_dir() else [q]
    if not files:
        print("tl_read.py: no gbb-timeline-*.bin found")
        return 1
    rc = 0
    for path in files:
        try:
            _, fr, _, lines = read_file(path)
        except (OSError, ValueError) as e:
            print("tl_read.py: %s: NOT READ (%s)" % (path, e))
            rc = 1
            continue
        if not fr:
            rc = 1
        text = "\n".join(lines) + "\n"
        if "--stdout" in argv:
            sys.stdout.write(text)
        else:
            out = path.with_name(path.name.split(".bin")[0] + ".txt")
            out.write_text(text)
            print("tl_read.py: %s -> %s (%d frames)" % (path.name, out, len(fr)))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
