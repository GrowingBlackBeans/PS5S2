#!/usr/bin/env python3
"""Tests for memmap.py on a synthetic run folder whose lines are built from the format strings in a186-gbb5's eboot
(when it's on this machine) the way the console builds them. Run: python3 tests/test_memmap.py."""
import os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import memmap  # noqa: E402

EBOOT = os.environ.get("GBB5_EBOOT", "")   # optional: gbb5's eboot.bin; unset, the source's strings are used
SRC = {  # vk_texture_cache.cpp (1310) and headless/heap_arenas.inc eden_heap_page_map (a186-gbb5)
    "line": "EDEN_UP_MEM_MAP_EVERY %u: vma blocks %llu MiB, used %llu, slack %llu; separate pools (MiB blocks/used/slack): "
            "buffers %s, sparse pages %s, trimmed images %s; heap %s%s",
    "pool": "%llu/%llu/%llu",
    "bin": " %s=%llu/%llu",
    "arena": "; arena pages",
    "space": "space pages",
    "map": "; map: the MKW_VMA_MAP line below",
}


def formats():
    if not EBOOT or not os.path.exists(EBOOT):
        return SRC, "source"
    s = set(subprocess.run(["strings", "-a", EBOOT], capture_output=True, text=True).stdout.split("\n"))
    found = {k: v for k, v in SRC.items() if v in s or (v + "\n") in s or any(x.startswith(v) for x in s if len(v) > 20)}
    return found, "eboot"


def c_printf(fmt, *args):
    it = iter(args)
    return re.sub(r"%(llu|u|s)", lambda m: str(next(it)), fmt)


def heap_text(F, space, arena):
    out = F["space"] + "".join(c_printf(F["bin"], k, *v) for k, v in space.items())
    return out + F["arena"] + "".join(c_printf(F["bin"], k, *v) for k, v in arena.items())


def main():
    F, where = formats()
    checks = [(f"every format string found in the {where}", len(F) == len(SRC))]
    if len(F) != len(SRC):
        print("FAIL missing:", sorted(set(SRC) - set(F))); return 1
    pool = lambda b, u: c_printf(F["pool"], b, u, b - u)
    space = {"empty": (10, 0), "lt5": (40, 3), "5_25": (20, 6), "25_50": (5, 3), "50_90": (100, 150), "ge90": (300, 590)}
    arena = {"empty": (2, 0), "lt5": (4, 0), "5_25": (1, 0), "25_50": (0, 0), "50_90": (8, 12), "ge90": (50, 99)}
    mk = lambda n, vb, vu, bb, bu, mp: c_printf(F["line"], n, vb, vu, vb - vu, pool(bb, bu), pool(64, 60), pool(0, 0),
                                               heap_text(F, space, arena), F["map"] if mp else "")
    R = "RADV_PS5_MEMORY t_s={} pool_mib=12352 available_mib=900 driver_mib=900 retired_mib=0"
    st_lines = [R.format(100), mk(1, 1500, 1400, 300, 290, True),          # walk
                R.format(140), mk(2, 1600, 1450, 320, 300, True),          # walk
                R.format(200), mk(3, 2900, 2300, 900, 400, False),         # load (500 MiB pool slack)
                R.format(300), mk(4, 3000, 2350, 900, 380, False),         # after
                "EDEN_UP_MEM_MAP_EVERY 5: vma blocks 1 MiB, used 1, slack 0; separate pools (MiB blocks/used/slack): "
                "buffers 1/1/0, sparse pages 0/0/0, trimmed images 0/0/0; heap not available"]
    d = tempfile.mkdtemp()
    open(os.path.join(d, "stderr.log"), "w").write("\n".join(st_lines) + "\n")
    spans = {"walk": (90.0, 160.0), "load": (160.0, 250.0), "after": (250.0, 470.0), "guest_start": 4.0}
    doc = memmap.lines(d, spans)
    L = doc["lines"]
    s = memmap.summarise(doc)
    checks += [
        ("five lines read", len(L) == 5),
        ("placed and given stretches", [x["t"] for x in L] == [100, 140, 200, 300, 300] and
         [x["stretch"] for x in L][:4] == ["walk", "walk", "load", "after"]),
        ("time from the black", L[2]["t_from_black"] == 40),
        ("vma and the buffer pool", L[2]["vma_slack_mib"] == 600 and L[2]["buffers_slack_mib"] == 500),
        ("other pools", L[0]["sparse"] == [64, 60, 4] and L[0]["trimmed"] == [0, 0, 0]),
        ("map flag", [x["map"] for x in L] == [True, True, False, False, False]),
        ("heap bins parsed, both kinds", L[0]["heap"]["space"]["ge90"] == (300, 590) and L[0]["heap"]["arena"]["50_90"] == (8, 12)),
        ("heap free = empty pages x 2", L[0]["heap_free_mib"] == (10 + 2) * 2),
        ("heap pinned = pages under 25% x 2, and what keeps them", L[0]["heap_pinned_mib"] == (40 + 20 + 4 + 1) * 2 and
         L[0]["heap_pinned_live_mib"] == 3 + 6 + 0 + 0),
        ("heap not available is None, not 0", L[4]["heap"] is None and L[4]["heap_free_mib"] is None),
        ("medians by stretch", s["walk"]["buffers_slack_mib"] == 15 and s["walk"]["lines"] == 2),
        ("first after the black", s["first_after_black"]["t_from_black"] == 40 and s["first_after_black"]["buffers_slack_mib"] == 500),
        ("medians skip a missing heap", s["after"]["heap_free_mib"] == 24),
        ("maps counted", s["maps"] == 2),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    print(f"{len(checks) - len(bad)} of {len(checks)} pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
