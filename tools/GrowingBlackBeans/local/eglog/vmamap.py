#!/usr/bin/env python3
"""vmamap.py: the slack inside the Vulkan allocator's blocks, from the maps the alpha writes (mkw-vma-*.json).

    vmamap.py show  RUNDIR [RUNDIR ...]   one row per map: when, blocks, used, slack, where the slack is
    vmamap.py map   FILE.json             one map in full: by memory type and pool, blocks by fill, free ranges
    vmamap.py sum   RUNDIR [RUNDIR ...]   medians over maps (the corpus view), and the totals' spread

Options: --load-line N (default 92)  --json (one JSON document on stdout instead of the table)

Why (8 Dec 2026, register row S1, phase 6 gap 8). The census says ~645 MiB of the allocator's blocks hold nothing
five minutes after the black (182 controls), and the pool walk says the pool itself is used up at a refusal
(poolwalk.py). So the question for S1 is inside the blocks: how is that slack spread, and how much of it could be
given back? Each map is VMA's own detailed JSON (vmaBuildStatsString): every block of every memory type and pool,
every allocation in it (IMAGE_OPTIMAL, BUFFER, ...) and every free range (FREE).

What it reads per map, per memory type and pool (the default pools, 8 MiB blocks in the control; the custom pool,
16 MiB; dedicated allocations, memory of their own, have no slack):
  - blocks, block MiB, used MiB, slack MiB (VMA's UnusedBytes), empty blocks;
  - free ranges by size: under 64 KiB, 64 KiB-1 MiB, 1-2 MiB, 2-8 MiB, 8 MiB and over;
  - blocks by fill: empty, under 25%, 25-50%, 50-90%, 90% and over, with the slack in each;
  - mixed blocks: blocks that hold both images and buffers (things that likely live for different lengths of time);
  - sparse blocks (under a quarter full): how many, the live allocations that keep them open, and their size;
  - **the packing bound**: blocks that would be left empty if every live allocation in a pool were moved down
    into as few blocks as its used bytes need (ceil(used / block size)); its MiB is the most a defragmenter could
    give back from that pool at that moment. An upper bound: it ignores alignment, granularity, and allocations
    that can't move (mapped, in use by the GPU).

Cautions:
  - **A map is written only when something triggers it.** In the alpha: EDEN_UP_AREA_VMA_SNAPSHOT=1 (on in the
    control) writes one when the allocator holds over 512 MiB that no census field names (at most 3 a session,
    tags 900001-900003); EDEN_UP_VMA_SLACK_MAP=<MiB> (not in the control) when the pool is short and the slack is
    over <MiB> (tags 90001n); a186-gbb5's EDEN_UP_MEM_MAP_EVERY_S=<s> writes them on a clock (tags 9001nn). So maps are taken at stressed moments, not at random: never read them as "the
    typical run".
  - **The map carries no time.** It is placed at the t_s of the last RADV_PS5_MEMORY line before its MKW_VMA_MAP
    line (as poolwalk.py does), and the black is memfree's. The stderr carries no pid, so a map is placed only
    when its tag is in exactly one MKW_VMA_MAP line and one map file: another process's map in the folder, or a
    crash relaunch with the same tag, is read with no time and counted as unplaced.
  - **A logs/ folder keeps maps from earlier processes** (the console's logs folder is not emptied between sessions:
    runPlay6/logs holds 15 maps from 6 pids, and its stderr has none of their lines). Those are unplaced: their
    run, build and time are unknown. `sum --placed` leaves them out. A map copied into two folders (same bytes)
    counts once.
  - Sizes are bytes in the file, MiB here (2^20).

File choice, the clock and the black come from memfree.py (imported, not copied).
"""

import argparse
import glob
import hashlib
import json
import math
import os
import re
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memfree  # noqa: E402

MIB = 1 << 20
RANGE_BINS = [("lt64k", 0, 64 << 10), ("64k_1m", 64 << 10, MIB), ("1m_2m", MIB, 2 * MIB), ("2m_8m", 2 * MIB, 8 * MIB),
              ("ge8m", 8 * MIB, None)]
FILL_BINS = [("empty", None, None), ("lt25", 0, 0.25), ("25_50", 0.25, 0.5), ("50_90", 0.5, 0.9), ("ge90", 0.9, None)]
NAME = re.compile(r"mkw-vma-(\d+)-(\d+)\.json$")
MAPLINE = re.compile(r"^MKW_VMA_MAP tag=(\d+) bytes=(\d+) written=(\d+)")
TRIGGER = re.compile(r"^(EDEN_UP_AREA_VMA_SNAPSHOT|EDEN_UP_VMA_SLACK_MAP|EDEN_UP_MEM_MAP_EVERY) (\d+): (.*)")


def mib(x):
    return round(x / MIB, 1)


def _range_bin(size):
    for k, lo, hi in RANGE_BINS:
        if size >= lo and (hi is None or size < hi):
            return k
    return RANGE_BINS[-1][0]


def _fill_bin(total, unused):
    if total <= 0:
        return None
    if unused >= total:
        return "empty"
    f = (total - unused) / total
    for k, lo, hi in FILL_BINS[1:]:
        if f >= lo and (hi is None or f < hi):
            return k
    return FILL_BINS[-1][0]


def _pool(name, kind, preferred, blocks, dedicated):
    """One pool's numbers. blocks: VMA's {index: block}; dedicated: VMA's list."""
    p = {"pool": name, "kind": kind, "block_mib": mib(preferred) if preferred else None, "blocks": 0, "block_bytes": 0,
         "used_bytes": 0, "slack_bytes": 0, "empty_blocks": 0, "empty_bytes": 0, "mixed_blocks": 0, "mixed_slack_bytes": 0,
         "ranges": {k: [0, 0] for k, *_ in RANGE_BINS}, "fill": {k: [0, 0] for k, *_ in FILL_BINS},
         "image_bytes": 0, "buffer_bytes": 0, "other_bytes": 0, "allocations": 0,
         "dedicated": len(dedicated), "dedicated_bytes": sum(d.get("Size", 0) for d in dedicated), "largest_free": 0,
         "sparse_blocks": 0, "sparse_allocs": 0, "sparse_used_bytes": 0, "sparse_alloc_sizes": []}
    sizes = []
    for b in blocks.values():
        total, unused = b.get("TotalBytes", 0), b.get("UnusedBytes", 0)
        sizes.append(total)
        p["blocks"] += 1; p["block_bytes"] += total; p["used_bytes"] += total - unused; p["slack_bytes"] += unused
        p["allocations"] += b.get("Allocations", 0)
        fb = _fill_bin(total, unused)
        if fb:
            p["fill"][fb][0] += 1; p["fill"][fb][1] += unused
        if fb == "empty":
            p["empty_blocks"] += 1; p["empty_bytes"] += total
        kinds = set()
        for s in b.get("Suballocations", []):
            t, size = s.get("Type"), s.get("Size", 0)
            if t == "FREE":
                r = p["ranges"][_range_bin(size)]; r[0] += 1; r[1] += size
                p["largest_free"] = max(p["largest_free"], size)
            elif t and t.startswith("IMAGE"):
                p["image_bytes"] += size; kinds.add("image")
            elif t == "BUFFER":
                p["buffer_bytes"] += size; kinds.add("buffer")
            else:
                p["other_bytes"] += size
        if fb == "lt25":   # a block under a quarter full: what pins it open
            live = [s.get("Size", 0) for s in b.get("Suballocations", []) if s.get("Type") != "FREE"]
            p["sparse_blocks"] += 1; p["sparse_allocs"] += len(live); p["sparse_used_bytes"] += sum(live)
            p["sparse_alloc_sizes"] += live
        if kinds == {"image", "buffer"}:
            p["mixed_blocks"] += 1; p["mixed_slack_bytes"] += unused
    # the packing bound: the used bytes in as few blocks of this pool's size as they need
    bs = preferred or (max(sizes) if sizes else 0)
    need = math.ceil(p["used_bytes"] / bs) if bs and p["used_bytes"] else 0
    p["packing_frees_blocks"] = max(0, p["blocks"] - need)
    p["packing_frees_bytes"] = max(0, p["block_bytes"] - need * bs) if bs else 0
    return p


def read_map(path):
    """One map file: totals, and one entry per memory type and pool that has any block or dedicated allocation."""
    with open(path) as f:
        d = json.load(f)
    heaps = {}
    for hname, h in d.get("MemoryInfo", {}).items():
        for tname, t in h.get("MemoryPools", {}).items():
            heaps[tname] = {"heap": hname, "flags": t.get("Flags", [])}
    pools = []
    for tname, t in d.get("DefaultPools", {}).items():
        if t.get("Blocks") or t.get("DedicatedAllocations"):
            pools.append(_pool(tname, "default", t.get("PreferredBlockSize"), t.get("Blocks", {}),
                               t.get("DedicatedAllocations", [])))
    for tname, L in d.get("CustomPools", {}).items():
        for c in L:
            if c.get("Blocks") or c.get("DedicatedAllocations"):
                pools.append(_pool(f"{tname} pool {c.get('Name')}", "custom", c.get("PreferredBlockSize"),
                                   c.get("Blocks", {}), c.get("DedicatedAllocations", [])))
    for p in pools:
        h = heaps.get(p["pool"].split(" pool ")[0], {})
        p["heap"], p["flags"] = h.get("heap"), h.get("flags", [])
    m = NAME.search(os.path.basename(path))
    with open(path, "rb") as f:
        sha = hashlib.sha1(f.read()).hexdigest()[:12]
    tot = lambda k: sum(p[k] for p in pools)
    out = {"file": os.path.basename(path), "sha1": sha, "pid": int(m.group(1)) if m else None, "tag": m.group(2) if m else None,
           "vma_total_block_mib": mib(d.get("Total", {}).get("BlockBytes", 0)),
           "vma_total_alloc_mib": mib(d.get("Total", {}).get("AllocationBytes", 0)),
           "blocks": tot("blocks"), "block_mib": mib(tot("block_bytes")), "used_mib": mib(tot("used_bytes")),
           "slack_mib": mib(tot("slack_bytes")), "empty_blocks": tot("empty_blocks"), "empty_mib": mib(tot("empty_bytes")),
           "dedicated": tot("dedicated"), "dedicated_mib": mib(tot("dedicated_bytes")),
           "mixed_blocks": tot("mixed_blocks"), "mixed_slack_mib": mib(tot("mixed_slack_bytes")),
           "packing_frees_blocks": tot("packing_frees_blocks"), "packing_frees_mib": mib(tot("packing_frees_bytes")),
           "slack_in_ranges_mib": {k: mib(sum(p["ranges"][k][1] for p in pools)) for k, *_ in RANGE_BINS},
           "slack_by_fill_mib": {k: mib(sum(p["fill"][k][1] for p in pools)) for k, *_ in FILL_BINS},
           "blocks_by_fill": {k: sum(p["fill"][k][0] for p in pools) for k, *_ in FILL_BINS},
           "largest_free_mib": mib(max([p["largest_free"] for p in pools] or [0])),
           "sparse_blocks": tot("sparse_blocks"), "sparse_allocs": tot("sparse_allocs"),
           "sparse_used_mib": mib(tot("sparse_used_bytes")),
           "sparse_alloc_median_kib": round(st.median(s for p in pools for s in p["sparse_alloc_sizes"]) / 1024, 1)
           if any(p["sparse_alloc_sizes"] for p in pools) else None,
           "pools": pools}
    return out


def _stderr_files(rundir):
    main = memfree.stderr_of(rundir)
    out = [main] if main and os.path.exists(main) else []
    out += sorted(glob.glob(os.path.join(rundir, "crash-*-stderr.log")))
    return out


def maps(rundir, load_line=92):
    """Every map in one run folder (its top and logs/), each read and placed in time where its line is found once."""
    files = sorted(glob.glob(os.path.join(rundir, "mkw-vma-*.json")) + glob.glob(os.path.join(rundir, "logs", "mkw-vma-*.json")))
    # review of #92: a file named mkw-vma-*.json without the pid and the tag (a hand copy, "mkw-vma-old.json") is
    # left out and listed, rather than crashing on .group(2)
    odd = [f for f in files if not NAME.search(os.path.basename(f))]
    files = [f for f in files if f not in odd]
    r = memfree.readings(rundir, load_line=load_line, whole=True)
    radv = r.get("radv", []) if isinstance(r, dict) else []
    black = ((r.get("at_black") or {}).get("t_s")) if isinstance(r, dict) else None
    main = memfree.stderr_of(rundir)
    # each MKW_VMA_MAP line in the main stderr: its tag, the trigger line before it, and the time
    lines = {}
    if main and os.path.exists(main):
        L = memfree.read_text(main).split("\n")
        k, trig = 0, None
        for i, line in enumerate(L):
            t = TRIGGER.match(line)
            if t:
                trig = {"switch": t.group(1), "n": int(t.group(2)), "text": t.group(3)[:200]}
            m = MAPLINE.match(line)
            if not m:
                continue
            while k < len(radv) and radv[k]["line"] < i:
                k += 1
            ts = radv[k - 1]["t_s"] if k > 0 else None
            lines.setdefault(m.group(1), []).append({"line": i, "t_s": ts, "written": m.group(3) == "1", "trigger": trig})
            trig = None
    out = {"run": os.path.basename(os.path.normpath(rundir)), "black_t_s": black, "maps": [], "names_left_out": [os.path.basename(f) for f in odd]}
    tags = [NAME.search(os.path.basename(f)).group(2) for f in files]
    for f in files:
        x = read_map(f)
        hit = lines.get(x["tag"], [])
        if len(hit) == 1 and tags.count(x["tag"]) == 1:
            h = hit[0]
            x.update({"placed": True, "t_s": h["t_s"], "trigger": h["trigger"],
                      "t_from_black_s": (h["t_s"] - black) if (h["t_s"] is not None and black is not None) else None})
        else:
            x.update({"placed": False, "t_s": None, "t_from_black_s": None, "trigger": None,
                      "why_unplaced": f"{len(hit)} MKW_VMA_MAP lines and {tags.count(x['tag'])} maps with tag {x['tag']}"})
        out["maps"].append(x)
    return out


ROW = ("blocks", "block_mib", "used_mib", "slack_mib", "empty_mib", "mixed_slack_mib", "packing_frees_mib",
       "dedicated_mib", "largest_free_mib", "sparse_blocks", "sparse_allocs", "sparse_used_mib")


def unique(all_maps, placed_only=False):
    """Every map once (a map copied into two folders has the same bytes), placed ones only if asked."""
    seen, M = set(), []
    for r in all_maps:
        for x in r["maps"]:
            if x["sha1"] in seen:
                continue
            seen.add(x["sha1"])
            if placed_only and not x["placed"]:
                continue
            M.append(x)
    return M


def summary(all_maps, placed_only=False):
    """Medians over maps (each map counts once), with the range, and the slack's spread as medians of shares."""
    M = unique(all_maps, placed_only)
    if not M:
        return {"maps": 0}
    med = lambda k: round(st.median(x[k] for x in M), 1)
    out = {"maps": len(M), "duplicates_left_out": sum(len(r["maps"]) for r in all_maps) - len(unique(all_maps)),
           "unplaced_left_out": len(unique(all_maps)) - len(M),
           "runs": sum(1 for r in all_maps if r["maps"]), "placed": sum(1 for x in M if x["placed"]),
           "after_black": sum(1 for x in M if x["t_from_black_s"] is not None and x["t_from_black_s"] >= 0),
           **{k: med(k) for k in ROW}, "range": {k: (min(x[k] for x in M), max(x[k] for x in M)) for k in ROW}}
    share = lambda d, x: (d / x["slack_mib"]) if x["slack_mib"] else 0.0
    out["slack_share_in_ranges"] = {k: round(st.median(share(x["slack_in_ranges_mib"][k], x) for x in M), 3)
                                    for k, *_ in RANGE_BINS}
    out["slack_share_by_fill"] = {k: round(st.median(share(x["slack_by_fill_mib"][k], x) for x in M), 3)
                                  for k, *_ in FILL_BINS}
    out["packing_share_of_slack"] = round(st.median(share(x["packing_frees_mib"], x) for x in M), 3)
    return out


def _print_map(x):
    print(f"{x['file']}: {x['blocks']} blocks, {x['block_mib']} MiB; used {x['used_mib']}, slack {x['slack_mib']} "
          f"({x['empty_blocks']} empty blocks, {x['empty_mib']} MiB); packing would free {x['packing_frees_blocks']} "
          f"blocks, {x['packing_frees_mib']} MiB; dedicated {x['dedicated']} = {x['dedicated_mib']} MiB")
    print(f"  slack in free ranges: {x['slack_in_ranges_mib']}; by block fill: {x['slack_by_fill_mib']}")
    for p in x["pools"]:
        print(f"  {p['pool']:20} {p['kind']:7} {p['heap'] or '':7} block {p['block_mib']} MiB: {p['blocks']:4d} blocks "
              f"{mib(p['block_bytes']):7} MiB, used {mib(p['used_bytes']):7}, slack {mib(p['slack_bytes']):6}, "
              f"empty {p['empty_blocks']}, mixed {p['mixed_blocks']}, packing frees {mib(p['packing_frees_bytes'])}; "
              f"images {mib(p['image_bytes'])}, buffers {mib(p['buffer_bytes'])}; dedicated {p['dedicated']} = "
              f"{mib(p['dedicated_bytes'])}")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("show", "map", "sum"))
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--load-line", type=int, default=92)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--placed", action="store_true", help="sum: only maps whose line was found (provenance known)")
    a = ap.parse_args(argv)
    if a.cmd == "map":
        x = read_map(a.paths[0])
        print(json.dumps(x, indent=1)) if a.json else _print_map(x)
        return 0
    R = [maps(p, a.load_line) for p in a.paths]
    if a.cmd == "show":
        rows = [{"run": r["run"], **{k: x.get(k) for k in ("file", "tag", "placed", "t_from_black_s", *ROW,
                                                          "packing_frees_blocks", "empty_blocks", "mixed_blocks")},
                 "trigger": (x["trigger"] or {}).get("switch")} for r in R for x in r["maps"]]
        if a.json:
            print(json.dumps(rows, indent=1))
        else:
            for row in rows:
                print(json.dumps(row))
        return 0
    s = summary(R, a.placed)
    print(json.dumps(s, indent=1) if a.json else "\n".join(f"{k}: {v}" for k, v in s.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
