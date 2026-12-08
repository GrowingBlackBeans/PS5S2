#!/usr/bin/env python3
"""memmap.py: VMA slack, the separate pools and the heap's pages by fill, on a clock, from a186-gbb5's
EDEN_UP_MEM_MAP_EVERY lines (stderr).

    memmap.py show  RUNDIR [RUNDIR ...]   per run: medians by stretch (walk, load, after the black), the first line
                                          after the black and the last
    memmap.py lines RUNDIR                every line in one run, placed in time, with its stretch

Options: --json

Why (8 Dec 2026, register row S1, phase 6 gap 8). The allocator's maps on disk (vmamap.py) put the large slack in the
buffer cache's own pool, held open by small buffers, but only in cold and arm starts, at moments of the maps' own
choosing. gbb5 writes the same picture on a clock (EDEN_UP_MEM_MAP_EVERY_S=<s>), one line each time, and the full map
for the first few (read those with vmamap.py). Each line also carries the heap's committed 2 MiB pages by how full
they are, the heap's side of S1 (its ~290 MiB "fragmented"), which no map shows:

  EDEN_UP_MEM_MAP_EVERY n: vma blocks B MiB, used U, slack S; separate pools (MiB blocks/used/slack): buffers b/u/s,
  sparse pages b/u/s, trimmed images b/u/s; heap space pages empty=p/m lt5=p/m 5_25=p/m 25_50=p/m 50_90=p/m
  ge90=p/m; arena pages empty=... [; map: the MKW_VMA_MAP line below]

(p pages of 2 MiB, m MiB live in them; "heap not available" when the heap's hook isn't linked.)

Derived here, per line:
  - heap_free_mib: empty pages x 2 MiB (what a page give-back could return);
  - heap_pinned_mib / heap_pinned_live_mib: pages under 25% full, their 2 MiB each, and the bytes that keep them;
  - buffers_slack_mib: the buffer pool's slack (S1's measured target).

Cautions:
  - **No time on the line.** Each line is placed at the t_s of the last RADV_PS5_MEMORY line before it (the app clock,
    whole seconds), as poolwalk.py and vmamap.py; a line is given to stretch.py's stretch that holds it.
  - Lines come every <s> seconds **of census answers**, on the GPU thread: a long stall delays one.
  - A heap bin's MiB is rounded down per bin on the console (>> 20).
"""

import argparse
import json
import os
import re
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memfree  # noqa: E402
import stretch  # noqa: E402

LINE = re.compile(r"^EDEN_UP_MEM_MAP_EVERY (\d+): vma blocks (\d+) MiB, used (\d+), slack (\d+); separate pools "
                  r"\(MiB blocks/used/slack\): buffers (\d+)/(\d+)/(\d+), sparse pages (\d+)/(\d+)/(\d+), "
                  r"trimmed images (\d+)/(\d+)/(\d+); heap (.*?)(; map: the MKW_VMA_MAP line below)?$")
BIN = re.compile(r"(empty|lt5|5_25|25_50|50_90|ge90)=(\d+)/(\d+)")
BINS = ("empty", "lt5", "5_25", "25_50", "50_90", "ge90")
PAGE_MIB = 2
ROW = ("vma_slack_mib", "buffers_slack_mib", "buffers_blocks_mib", "heap_free_mib", "heap_pinned_mib",
       "heap_pinned_live_mib")


def parse_heap(text):
    """{'space': {bin: (pages, live MiB)}, 'arena': {...}} from the heap part of a line; None if not available."""
    if "space pages" not in text:
        return None
    out = {}
    for part, key in ((text.split("; arena pages")[0], "space"),
                      (text.split("; arena pages")[1] if "; arena pages" in text else "", "arena")):
        out[key] = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in BIN.finditer(part)}
    return out


def lines(rundir, spans=None):
    r = memfree.readings(rundir, whole=True)
    radv = r.get("radv", []) if isinstance(r, dict) else []
    path = memfree.stderr_of(rundir)
    spans = spans if spans is not None else stretch.stretches(rundir)
    black = spans["load"][0] if spans.get("load") else None
    out = {"run": os.path.basename(os.path.normpath(rundir)), "black_t": black, "lines": []}
    if not path:
        return out
    k = 0
    for i, line in enumerate(memfree.read_text(path).split("\n")):
        m = LINE.match(line)
        if not m:
            continue
        while k < len(radv) and radv[k]["line"] < i:
            k += 1
        t = radv[k - 1]["t_s"] if k > 0 else None
        g = [int(x) for x in m.groups()[:13]]
        heap = parse_heap(m.group(14))
        x = {"n": g[0], "t": t, "t_from_black": (t - black) if (t is not None and black is not None) else None,
             "stretch": stretch.which(t, spans) if t is not None else None, "map": bool(m.group(15)),
             "vma_blocks_mib": g[1], "vma_used_mib": g[2], "vma_slack_mib": g[3],
             "buffers_blocks_mib": g[4], "buffers_used_mib": g[5], "buffers_slack_mib": g[6],
             "sparse": g[7:10], "trimmed": g[10:13], "heap": heap}
        if heap:
            both = lambda b: [heap[s].get(b, (0, 0)) for s in ("space", "arena")]
            x["heap_free_mib"] = sum(p for p, _ in both("empty")) * PAGE_MIB
            pin = both("lt5") + both("5_25")
            x["heap_pinned_mib"] = sum(p for p, _ in pin) * PAGE_MIB
            x["heap_pinned_live_mib"] = sum(lv for _, lv in pin)
            x["heap_pages"] = sum(p for s in ("space", "arena") for p, _ in heap[s].values())
        else:
            x["heap_free_mib"] = x["heap_pinned_mib"] = x["heap_pinned_live_mib"] = x["heap_pages"] = None
        out["lines"].append(x)
    return out


def summarise(doc):
    """Medians by stretch; the first line at or after the black and the last line, each with the ROW numbers."""
    row = {"run": doc["run"], "lines": len(doc["lines"]), "maps": sum(1 for x in doc["lines"] if x["map"])}
    pick = lambda x: {k: x.get(k) for k in ("t_from_black",) + ROW} if x else None
    for n in stretch.NAMES:
        L = [x for x in doc["lines"] if x["stretch"] == n]
        row[n] = ({k: (st.median(v) if (v := [x[k] for x in L if x.get(k) is not None]) else None) for k in ROW}
                  | {"lines": len(L)}) if L else None
    after = [x for x in doc["lines"] if x["t_from_black"] is not None and x["t_from_black"] >= 0]
    row["first_after_black"] = pick(after[0] if after else None)
    row["last"] = pick(doc["lines"][-1] if doc["lines"] else None)
    return row


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("show", "lines"))
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "lines":
        doc = lines(a.runs[0])
        if a.json:
            print(json.dumps(doc, indent=1))
        else:
            print(f"{doc['run']}: {len(doc['lines'])} lines, black at {doc['black_t']}")
            for x in doc["lines"]:
                print(f"  {x['n']:3d} t={x['t']!s:>5} ({x['t_from_black']!s:>5} from black) {x['stretch'] or '-':6} "
                      f"vma slack {x['vma_slack_mib']:5d}  buffers {x['buffers_blocks_mib']}/{x['buffers_used_mib']}/"
                      f"{x['buffers_slack_mib']}  heap free {x['heap_free_mib']} pinned {x['heap_pinned_mib']} "
                      f"(live {x['heap_pinned_live_mib']}){'  +map' if x['map'] else ''}")
        return 0
    rows = [summarise(lines(r)) for r in a.runs]
    print(json.dumps(rows, indent=1) if a.json else "\n".join(json.dumps(x) for x in rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
