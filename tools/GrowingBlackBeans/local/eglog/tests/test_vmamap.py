#!/usr/bin/env python3
"""Tests for vmamap.py on a synthetic run folder with a hand-made map. Run: python3 tests/test_vmamap.py."""
import json, os, shutil, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import vmamap  # noqa: E402

M = 1 << 20


def block(parts):
    """parts: [(type, MiB)] in order; FREE ranges are slack. An 8 MiB block unless the parts say otherwise."""
    subs, off = [], 0
    for t, mb in parts:
        subs.append({"Offset": off, "Type": t, "Size": int(mb * M), "Usage": 1}); off += int(mb * M)
    unused = sum(int(mb * M) for t, mb in parts if t == "FREE")
    return {"MapRefCount": 0, "TotalBytes": off, "UnusedBytes": unused,
            "Allocations": sum(1 for t, _ in parts if t != "FREE"), "UnusedRanges": sum(1 for t, _ in parts if t == "FREE"),
            "Suballocations": subs}


def the_map():
    t0 = {  # 8 MiB blocks: full of images; an empty one; a quarter-full mixed one; a half-full one
        "0": block([("IMAGE_OPTIMAL", 8)]),
        "1": block([("FREE", 8)]),
        "2": block([("IMAGE_OPTIMAL", 1), ("BUFFER", 1), ("FREE", 0.03125), ("FREE", 5.96875)]),
        "3": block([("IMAGE_OPTIMAL", 4), ("FREE", 1.5), ("FREE", 2.5)]),
    }
    return {
        "General": {}, "Total": {"BlockBytes": 48 * M, "AllocationBytes": 30 * M},
        "MemoryInfo": {"Heap 1": {"Flags": ["DEVICE_LOCAL"], "MemoryPools": {"Type 0": {"Flags": ["DEVICE_LOCAL"]}}}},
        "DefaultPools": {"Type 0": {"PreferredBlockSize": 8 * M, "Blocks": t0,
                                    "DedicatedAllocations": [{"Type": "IMAGE_OPTIMAL", "Size": 64 * M, "Usage": 1}]},
                         "Type 1": {"PreferredBlockSize": 8 * M, "Blocks": {}, "DedicatedAllocations": []}},
        "CustomPools": {"Type 0": [{"Name": "0", "PreferredBlockSize": 16 * M,
                                    "Blocks": {"0": block([("BUFFER", 16)])}, "DedicatedAllocations": []}]},
    }


def main():
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "logs"))
    with open(os.path.join(d, "mkw-vma-77-900001.json"), "w") as f:
        json.dump(the_map(), f)
    with open(os.path.join(d, "logs", "mkw-vma-55-900002.json"), "w") as f:   # an earlier process's map: no line, unplaced
        m = the_map(); m["Total"]["BlockBytes"] += 1; json.dump(m, f)
    lines = [
        "RADV_PS5_MEMORY t_s=140 pool_mib=12352 available_mib=1200 driver_mib=900 retired_mib=0",
        "[EglantinePS5] test: EDEN_TEST wait_met line=92 at=120.0 score=-11 looks=17",
        "RADV_PS5_MEMORY t_s=170 pool_mib=12352 available_mib=10 driver_mib=900 retired_mib=0",
        "EDEN_UP_AREA_VMA_SNAPSHOT 1: the allocator uses 2213 MiB, 637 MiB of it in no census field",
        "MKW_VMA_MAP tag=900001 bytes=1000 written=1",
    ]
    with open(os.path.join(d, "stderr.log"), "w") as f:
        f.write("\n".join(lines) + "\n")
    x = vmamap.read_map(os.path.join(d, "mkw-vma-77-900001.json"))
    t0 = next(p for p in x["pools"] if p["pool"] == "Type 0")
    cu = next(p for p in x["pools"] if p["kind"] == "custom")
    r = vmamap.maps(d)
    placed = [m for m in r["maps"] if m["placed"]]
    s_all, s_placed = vmamap.summary([r]), vmamap.summary([r], placed_only=True)
    shutil.copytree(d, d + "-copy")
    s_dup = vmamap.summary([r, vmamap.maps(d + "-copy")])
    with open(os.path.join(d + "-copy", "logs", "mkw-vma-56-900001.json"), "w") as f:   # two maps share one line's tag
        m = the_map(); m["Total"]["BlockBytes"] += 2; json.dump(m, f)
    amb = vmamap.maps(d + "-copy")
    sp = the_map()
    sp["DefaultPools"]["Type 0"]["Blocks"]["4"] = block([("IMAGE_OPTIMAL", 0.5), ("FREE", 3.5), ("IMAGE_OPTIMAL", 0.25),
                                                        ("FREE", 3.75)])
    with open(os.path.join(d, "sparse.json"), "w") as f:
        json.dump(sp, f)
    y = vmamap.read_map(os.path.join(d, "sparse.json"))
    # review of #92: a map at exactly 0 s from the black counts after it; a file named without pid and tag is left out
    z = tempfile.mkdtemp()
    with open(os.path.join(z, "mkw-vma-77-900001.json"), "w") as f:
        json.dump(the_map(), f)
    with open(os.path.join(z, "mkw-vma-old.json"), "w") as f:
        json.dump(the_map(), f)
    with open(os.path.join(z, "stderr.log"), "w") as f:
        f.write("\n".join([lines[0], lines[1], lines[3], lines[4]]) + "\n")   # no driver line after the black
    rz = vmamap.maps(z)
    sz = vmamap.summary([rz])
    checks = [
        ("a map at 0 s from the black counts after it", len(rz["maps"]) == 1 and rz["maps"][0]["t_from_black_s"] == 0
         and sz["after_black"] == 1),
        ("a name without pid and tag is left out, not a crash", rz["names_left_out"] == ["mkw-vma-old.json"]),
        ("a sparse block: two small images pin it", y["sparse_blocks"] == 1 and y["sparse_allocs"] == 2 and
         y["sparse_alloc_median_kib"] == 384.0 and y["blocks_by_fill"]["lt25"] == 1),
        ("pools with blocks or dedicated only", sorted(p["pool"] for p in x["pools"]) == ["Type 0", "Type 0 pool 0"]),
        ("blocks and MiB", x["blocks"] == 5 and x["block_mib"] == 48.0),
        ("used and slack", x["used_mib"] == 30.0 and x["slack_mib"] == 18.0),
        ("empty blocks", x["empty_blocks"] == 1 and x["empty_mib"] == 8.0),
        ("free ranges binned", x["slack_in_ranges_mib"] == {"lt64k": 0.0, "64k_1m": 0.0, "1m_2m": 1.5, "2m_8m": 8.5,
                                                            "ge8m": 8.0}),
        ("tiny range binned", t0["ranges"]["lt64k"][0] == 1 and t0["ranges"]["2m_8m"][0] == 2),
        ("blocks by fill", x["blocks_by_fill"] == {"empty": 1, "lt25": 0, "25_50": 1, "50_90": 1, "ge90": 2}),
        ("slack by fill", x["slack_by_fill_mib"] == {"empty": 8.0, "lt25": 0.0, "25_50": 6.0, "50_90": 4.0, "ge90": 0.0}),
        ("mixed block", x["mixed_blocks"] == 1 and x["mixed_slack_mib"] == 6.0),
        ("packing bound: 14 MiB used needs 2 of 4 blocks", t0["packing_frees_blocks"] == 2 and
         t0["packing_frees_bytes"] == 16 * M and cu["packing_frees_blocks"] == 0),
        ("dedicated counted apart", x["dedicated"] == 1 and x["dedicated_mib"] == 64.0),
        ("images and buffers", t0["image_bytes"] == 13 * M and t0["buffer_bytes"] == 1 * M and cu["buffer_bytes"] == 16 * M),
        ("largest free", x["largest_free_mib"] == 8.0),
        ("heap from MemoryInfo", t0["heap"] == "Heap 1" and t0["flags"] == ["DEVICE_LOCAL"]),
        ("pid and tag", x["pid"] == 77 and x["tag"] == "900001"),
        ("two maps found, top and logs/", len(r["maps"]) == 2),
        ("the run's map placed at the last driver line", len(placed) == 1 and placed[0]["t_s"] == 170 and
         placed[0]["t_from_black_s"] == 30 and placed[0]["trigger"]["switch"] == "EDEN_UP_AREA_VMA_SNAPSHOT"),
        ("an earlier process's map in logs/ is unplaced", r["maps"][0]["placed"] is False or r["maps"][1]["placed"] is False),
        ("summary counts both; --placed one", s_all["maps"] == 2 and s_placed["maps"] == 1),
        ("a tag two maps share is placed for neither", sum(m["placed"] for m in amb["maps"]) == 0 and
         all("2 maps" in m["why_unplaced"] for m in amb["maps"] if m["tag"] == "900001")),
        ("gbb5's clock trigger is read", vmamap.TRIGGER.match("EDEN_UP_MEM_MAP_EVERY 3: vma blocks 1 MiB").group(1) == "EDEN_UP_MEM_MAP_EVERY"),
        ("a copied folder counts once", s_dup["maps"] == 2 and s_dup["duplicates_left_out"] == 2),
        ("no sparse block in the fixture", x["sparse_blocks"] == 0 and x["sparse_alloc_median_kib"] is None),
        ("packing share of slack", s_placed["packing_share_of_slack"] == round(16 / 18, 3)),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    shutil.rmtree(d); shutil.rmtree(d + "-copy")
    print(f"{len(checks) - len(bad)} of {len(checks)} pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
