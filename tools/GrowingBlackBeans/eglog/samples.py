#!/usr/bin/env python3
"""samples.py: where a sampled thread spends its time, from the stack sampler's windows (sample-*.bin).

    samples.py report ELF SAMPLE.bin [...]   per window: self and inclusive time by function, and the zones
    samples.py zones  ELF SAMPLE.bin [...]   only the zones, one row per window (with --json, one document)
    samples.py check  ELF SAMPLE.bin [...]   does each window belong to this ELF (its code size), how many samples

Options: --json  --top N (default 25)  --jit LOG (files with EDEN_JIT_MEMORY lines: pcs there are guest code)

Why (8 Dec 2026, register rows F3 and F5, phase 6 gaps 1 and 3b). The back thread's ~37 ms a frame has never been
broken into its steps on the alpha. The alpha carries the sampler (`headless/mkw_native_sample.inc`):
EDEN_SAMPLE_THREADS=GPUBack,GPU starts windows of EDEN_SAMPLE_COUNT samples (default 6000, one every 5 ms, ~30 s)
from EDEN_SAMPLE_START_S (default 90 s from the GPU threads' start), EDEN_SAMPLE_ROUNDS each (default 2). Each
window is logs/sample-<pid>-<window>-<thread>.bin. The alpha's own ELF (with its symbol table) is
eps5-build-tree/symbols/T186-alpha-llvm-pie.elf.

A port of our tools/GrowingBlackBeans/sample-report.py (11 Nov, the back-thread profile in GHB; itself after
viejunerd issue 21's frontend sampler). Kept from it: the file format, the call check on candidate return addresses,
callers from the frame-pointer chain first, else from the scanned stack words. New here:
  - names from the ELF's own symbol table, demangled with c++filt -n (or llvm-cxxfilt): no llvm-symbolizer, so it
    runs on the Mac without the build container. Function level only (no inlines, no file:line);
  - **zones**: each sample is given to the innermost function in its chain that names a zone (below). For GPUBack
    these are the back's steps inside RasterizerVulkan::PrepareDraw, plus compute, other work in GpuSplit::Execute,
    and waiting in GpuSplit::BackLoop. A sample whose chain reaches none is "unplaced";
  - JSON, a check command, and tests (tests/test_samples.py).

Cautions:
  - **Without frame pointers the chain is a guess from 64 stack words** (512 bytes). The alpha was built with
    EDEN_SAMPLER_FRAME_POINTERS off (its default), so a deep call loses its outer callers: those samples land in an
    inner zone or in "unplaced", never in a wrong outer one. The report gives the share with a frame-pointer chain
    and the share unplaced; read zones only when "unplaced" is small.
  - **busy_share counts unplaced samples as idle**, so it reads low by up to the unplaced share (review of #92);
    busy_placed_share gives busy among placed samples only. Report both, or the range between them.
  - A stack word that happens to point just after a call instruction is taken as a caller (the same check as
    sample-report.py); it can add a stale frame. Self time (the leaf pc) has no such doubt.
  - The console's logs/ folder keeps windows from earlier processes; pass the files of one run's pid.
  - A window from another build is refused by `check` (its code size differs from the ELF's .text).
"""

import argparse
import bisect
import collections
import json
import os
import re
import shutil
import struct
import subprocess
import sys

HEADER_WORDS = 13
MAGIC = 0x4D4B5753414D5032   # "MKWSAMP2"
NAME = re.compile(r"sample-(\d+)-(\d+)-([A-Za-z0-9_]+)\.bin$")

# Zones: (zone, pattern on the short function name). The innermost function in a sample's chain that matches any
# pattern decides its zone; the order here only breaks ties within one function.
ZONES = {
    "GPUBack": [
        ("flush_work", r"^Vulkan::RasterizerVulkan::FlushWork$"),
        ("pipeline_lookup", r"^Vulkan::PipelineCache::CurrentGraphicsPipeline"),
        ("configure", r"^Vulkan::GraphicsPipeline::(ConfigureImpl|ConfigureDelta|MakeConfigureSpecFunc)"),
        ("draw_record", r"^Vulkan::GraphicsPipeline::ConfigureDraw$"),
        ("dynamic_state", r"^Vulkan::RasterizerVulkan::UpdateDynamicStates$"),
        ("prepare_draw_rest", r"^Vulkan::RasterizerVulkan::PrepareDraw$"),
        ("draw_rest", r"^Vulkan::RasterizerVulkan::(Draw|DrawIndirect|DrawTexture)$"),
        ("compute", r"^Tegra::Engines::KeplerCompute::"),
        ("other_work", r"^VideoCommon::GpuSplit::Execute"),
        ("waiting", r"^VideoCommon::GpuSplit::BackLoop$"),
    ],
    "GPU": [
        ("list_writers", r"^(Tegra::(WaitForListWriters|CheckListWriters)|VideoCommon::GpuSplit::(WaitForWriters|"
                         r"WaitForSyncedWriters|WaitForLastSyncedWriter|WaitForListSync))$"),
        ("dma_read", r"^Tegra::Engines::Maxwell3D::FrontDmaRead"),
        ("drain", r"^VideoCommon::GpuSplit::(DrainAt|DrainTo|WaitFor|WaitForSent|WaitFrontReached)$"),
        ("fence_wait", r"radv_ps5_queue_wait_seq|MasterSemaphore::Wait"),
        ("decode", r"^Tegra::Engines::(Maxwell3D|KeplerCompute)::Front(Write|CallMethod|CallMultiMethod|RunMacro)"),
        ("idle", r"HostCommandQueue::PopWait"),
    ],
}
BACK_STEPS = ("flush_work", "pipeline_lookup", "configure", "draw_record", "dynamic_state", "prepare_draw_rest")


# ---------------------------------------------------------------------------------------------- the ELF
def _sections(data):
    shoff, = struct.unpack_from("<Q", data, 0x28)
    shentsize, shnum, shstrndx = struct.unpack_from("<HHH", data, 0x3A)
    headers = [struct.unpack_from("<IIQQQQIIQQ", data, shoff + i * shentsize) for i in range(shnum)]
    names_at = headers[shstrndx][4]
    out = {}
    for h in headers:
        end = data.index(b"\0", names_at + h[0])
        out[data[names_at + h[0]:end].decode()] = {"addr": h[3], "off": h[4], "size": h[5]}
    return out


def demangle(names):
    tool = shutil.which("llvm-cxxfilt") or shutil.which("c++filt")
    if not tool or not names:
        return list(names)
    args = [tool, "-n"] if os.path.basename(tool) == "c++filt" else [tool]
    out = subprocess.run(args, input="\n".join(names), capture_output=True, text=True).stdout.split("\n")
    return [o if o else n for o, n in zip(out, names)] if len(out) >= len(names) else list(names)


def short(name):
    """Drop argument lists and template arguments so one function is one name (as sample-report.py)."""
    name = re.sub(r"\(.*\)( const)?$", "", name)
    depth, out = 0, []
    for ch in name:
        if ch == "<":
            depth += 1
        elif ch == ">":
            depth = max(depth - 1, 0)
        elif depth == 0:
            out.append(ch)
    name = "".join(out).replace("(anonymous namespace)::", "")
    # a template function's demangled name starts with its return type ("void Vulkan::...::PrepareDraw"): drop it
    m = re.match(r"^[\w:*& ]+? ([\w~$]+(?:::[\w~$]+)+)$", name)
    return m.group(1) if m else name


class Elf:
    """.text and the function symbols of an ELF64 (little-endian), for address -> function."""

    def __init__(self, path):
        self.path = path
        with open(path, "rb") as f:
            self.data = f.read()
        s = _sections(self.data)
        self.text = s[".text"]
        self.starts, self.ends, self.raw = [], [], []
        if ".symtab" in s and ".strtab" in s:
            st, sr = s[".symtab"], s[".strtab"]
            syms = []
            for i in range(st["size"] // 24):
                nm, info, _o, _sh, val, size = struct.unpack_from("<IBBHQQ", self.data, st["off"] + i * 24)
                if info & 0xF == 2 and size:   # STT_FUNC with a size
                    end = self.data.index(b"\0", sr["off"] + nm)
                    syms.append((val, val + size, self.data[sr["off"] + nm:end].decode(errors="replace")))
            syms.sort()
            self.starts = [a for a, _, _ in syms]
            self.ends = [b for _, b, _ in syms]
            self.raw = [n for _, _, n in syms]
        self._names = {}

    def function(self, addr):
        """The index of the function holding addr, or None."""
        i = bisect.bisect_right(self.starts, addr) - 1
        return i if i >= 0 and addr < self.ends[i] else None

    def names(self, indices):
        """Short demangled names for symbol indices (cached; one c++filt call for the new ones)."""
        new = sorted({i for i in indices if i is not None and i not in self._names})
        for i, n in zip(new, demangle([self.raw[i] for i in new])):
            self._names[i] = short(n)
        return self._names

    def after_call(self, off):
        """Is the 8 bytes before text offset off the end of a call instruction (sample-report.py's check)?"""
        if not 8 <= off <= self.text["size"]:
            return False
        code = self.data[self.text["off"] + off - 8:self.text["off"] + off]
        if code[3] == 0xE8:
            return True
        for length in (2, 3, 4, 6, 7):
            at = code[8 - length:]
            if at[0] == 0xFF and at[1] & 0x38 == 0x10:
                return True
            if length >= 3 and at[0] & 0xF0 == 0x40 and at[1] == 0xFF and at[2] & 0x38 == 0x10:
                return True
        return False


# ---------------------------------------------------------------------------------------------- the windows
def read_window(path):
    with open(path, "rb") as f:
        raw = f.read()
    h = struct.unpack_from(f"<{HEADER_WORDS}Q", raw, 0)
    if h[0] != MAGIC:
        return {"file": os.path.basename(path), "error": "not a sampler v2 file"}
    _, pid, target, count, size, t0, t1, sent, ms, low, high, nstack, nframes = h
    m = NAME.search(os.path.basename(path))
    out = {"file": os.path.basename(path), "pid": pid, "target": target, "thread": m.group(3) if m else str(target),
           "window": int(m.group(2)) if m else None, "count": count, "signals": sent, "ms": ms,
           "code_start": t0, "code_size": t1 - t0, "samples": []}
    at = HEADER_WORDS * 8
    for _ in range(count):
        if at + size > len(raw):
            out["truncated"] = True
            break
        w = struct.unpack_from(f"<{size // 8}Q", raw, at)
        at += size
        out["samples"].append((w[0], w[5:5 + nstack], [f for f in w[5 + nstack:5 + nstack + nframes] if f]))
    return out


def chains(elf, win, jit=()):
    """Per sample: (leaf function index or a kind string, callers (indices, innermost first), had a fp chain)."""
    t0, tsz = win["code_start"], win["code_size"]
    base = elf.text["addr"]
    rows = []
    for pc, stack, frames in win["samples"]:
        leaf = elf.function(base + pc - t0) if t0 <= pc < t0 + tsz else (
            "[JIT: guest code]" if any(a <= pc < b for a, b in jit) else "[outside eboot]")
        def callers(words):
            out = []
            for w in words:
                if t0 <= w < t0 + tsz and elf.after_call(w - t0):
                    i = elf.function(base + w - t0 - 1)
                    if i is not None:
                        out.append(i)
            return out
        fp = callers(frames)
        rows.append((leaf, fp if fp else callers(stack), bool(fp)))
    return rows


def analyse(elf, win, top=25, jit=()):
    if "error" in win:
        return win
    rows = chains(elf, win, jit)
    idx = [x for leaf, cs, _ in rows for x in ([leaf] if isinstance(leaf, int) else []) + cs]
    N = elf.names(idx)
    nm = lambda x: N.get(x, "??") if isinstance(x, int) else x
    n = len(rows)
    self_, incl = collections.Counter(), collections.Counter()
    zones = collections.Counter()
    pats = [(z, re.compile(p)) for z, p in ZONES.get(win["thread"], [])]
    for leaf, cs, _fp in rows:
        names = [nm(leaf)] + [nm(c) for c in cs]
        self_[names[0]] += 1
        for f in set(names):
            incl[f] += 1
        if pats:
            zone = "unplaced"
            for f in names:   # innermost first
                hit = next((z for z, p in pats if p.search(f)), None)
                if hit:
                    zone = hit
                    break
            zones[zone] += 1
    share = lambda c: round(c / n, 4) if n else 0.0
    out = {k: win[k] for k in ("file", "pid", "thread", "window", "count", "signals", "ms")}
    out.update({"samples": n, "fp_chain_share": share(sum(1 for *_, fp in rows if fp)),
                "matches_elf": win["code_size"] == elf.text["size"],
                "self": [(f, share(c)) for f, c in self_.most_common(top)],
                "inclusive": [(f, share(c)) for f, c in incl.most_common(top)]})
    if pats:
        out["zones"] = {z: share(zones[z]) for z, _ in ZONES[win["thread"]]}
        out["zones"]["unplaced"] = share(zones["unplaced"])
        if win["thread"] == "GPUBack":
            busy = 1 - out["zones"]["waiting"] - out["zones"]["unplaced"]
            out["busy_share"] = round(busy, 4)
            # review of #92: busy_share counts unplaced samples as not busy, so it reads low by up to the unplaced
            # share; busy_placed_share is the same among placed samples only. The truth lies between the two.
            placed = 1 - out["zones"]["unplaced"]
            out["busy_placed_share"] = round((placed - out["zones"]["waiting"]) / placed, 4) if placed > 0 else None
            out["prepare_draw_share"] = round(sum(out["zones"][z] for z in BACK_STEPS), 4)
            out["steps_of_prepare_draw"] = ({z: round(out["zones"][z] / out["prepare_draw_share"], 4) for z in BACK_STEPS}
                                            if out["prepare_draw_share"] else None)
    return out


def _jit_ranges(paths):
    out = set()
    for p in paths:
        with open(p, errors="replace") as f:
            for line in f:
                m = re.search(r"EDEN_JIT_MEMORY code=([0-9a-f]+) held=\d+ of=(\d+)", line)
                if m:
                    out.add((int(m[1], 16), int(m[1], 16) + int(m[2])))
    return sorted(out)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("report", "zones", "check"))
    ap.add_argument("elf")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--jit", action="append", default=[])
    a = ap.parse_args(argv)
    elf = Elf(a.elf)
    files = [f for f in a.files if not f.endswith("-blocks.bin")]
    if a.cmd == "check":
        rows = []
        for f in files:
            w = read_window(f)
            rows.append({"file": w["file"], "thread": w.get("thread"), "samples": len(w.get("samples", [])),
                         "matches_elf": w.get("code_size") == elf.text["size"], "error": w.get("error")})
        print(json.dumps(rows, indent=1) if a.json else "\n".join(json.dumps(r) for r in rows))
        return 0 if all(r["matches_elf"] for r in rows) else 1
    jit = _jit_ranges(a.jit)
    R = []
    for f in files:
        w = read_window(f)
        if "error" not in w and w["code_size"] != elf.text["size"]:
            R.append({"file": w["file"], "error": f"code size 0x{w['code_size']:x}, the ELF's .text 0x{elf.text['size']:x}: another build"})
            continue
        R.append(analyse(elf, w, a.top, jit))
    if a.cmd == "zones":
        R = [{k: r.get(k) for k in ("file", "thread", "samples", "fp_chain_share", "busy_share", "prepare_draw_share",
                                     "zones", "steps_of_prepare_draw", "error") if k in r} for r in R]
    if a.json:
        print(json.dumps(R, indent=1))
        return 0
    for r in R:
        if "error" in r:
            print(f"{r['file']}: {r['error']}")
            continue
        print(f"\n=== {r['file']}: {r.get('thread')}, {r.get('samples')} samples"
              + (f" of {r['signals']} signals over {r['ms'] / 1000:.1f} s" if 'ms' in r else "")
              + f"; frame-pointer chain on {100 * r.get('fp_chain_share', 0):.0f}%")
        if r.get("zones"):
            print("  zones: " + ", ".join(f"{z} {100 * v:.1f}%" for z, v in r["zones"].items()))
            if r.get("steps_of_prepare_draw"):
                print(f"  busy {100 * r['busy_share']:.1f}%, in PrepareDraw's steps {100 * r['prepare_draw_share']:.1f}%: "
                      + ", ".join(f"{z} {100 * v:.1f}%" for z, v in r["steps_of_prepare_draw"].items()))
        for key, label in (("self", "self (where the thread was)"), ("inclusive", "inclusive (inside it somewhere)")):
            if key in r:
                print(f"  -- {label}")
                for f, s in r[key]:
                    print(f"  {100 * s:5.1f}%  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
