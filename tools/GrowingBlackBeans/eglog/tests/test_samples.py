#!/usr/bin/env python3
"""Tests for samples.py on a hand-built ELF and sample window (and the alpha's ELF if it's on this machine).
Run: python3 tests/test_samples.py."""
import json, os, struct, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import samples  # noqa: E402

FUNCS = [  # (name, start, end) as text offsets; .text sits at address 0, as in the alpha's ELF
    ("VideoCommon::GpuSplit::BackLoop", 0x100, 0x200),
    ("VideoCommon::GpuSplit::Execute", 0x200, 0x300),
    ("Vulkan::RasterizerVulkan::PrepareDraw", 0x300, 0x400),
    ("Vulkan::GraphicsPipeline::ConfigureImpl", 0x400, 0x500),
    ("Vulkan::RasterizerVulkan::FlushWork", 0x500, 0x600),
    ("Helper::Leaf", 0x600, 0x700),
]
RET = {"BackLoop": 0x150, "Execute": 0x250, "PrepareDraw": 0x350, "FlushWork": 0x550}   # just after a call each
NOCALL = 0x450   # inside ConfigureImpl, but not after a call
TEXT_SIZE, TEXT_OFF = 0x800, 0x1000
CODE_START = 0x7F0000000000   # where the code sits in the process


def build_elf(path):
    text = bytearray(TEXT_SIZE)
    for r in RET.values():
        text[r - 5] = 0xE8   # a call rel32 ends at r
    strtab = b"\0"; syms = [b"\0" * 24]
    for name, a, b in FUNCS:
        syms.append(struct.pack("<IBBHQQ", len(strtab), 0x12, 0, 1, a, b - a)); strtab += name.encode() + b"\0"
    symtab = b"".join(syms)
    shstr = b"\0.text\0.symtab\0.strtab\0.shstrtab\0"
    o_sym = TEXT_OFF + TEXT_SIZE; o_str = o_sym + len(symtab); o_shs = o_str + len(strtab); shoff = (o_shs + len(shstr) + 7) & ~7
    sh = [struct.pack("<IIQQQQIIQQ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
          struct.pack("<IIQQQQIIQQ", 1, 1, 6, 0, TEXT_OFF, TEXT_SIZE, 0, 0, 16, 0),
          struct.pack("<IIQQQQIIQQ", 7, 2, 0, 0, o_sym, len(symtab), 3, 1, 8, 24),
          struct.pack("<IIQQQQIIQQ", 15, 3, 0, 0, o_str, len(strtab), 0, 0, 1, 0),
          struct.pack("<IIQQQQIIQQ", 23, 3, 0, 0, o_shs, len(shstr), 0, 0, 1, 0)]
    hdr = bytearray(64); hdr[:4] = b"\x7fELF"; hdr[4] = 2; hdr[5] = 1
    struct.pack_into("<Q", hdr, 0x28, shoff); struct.pack_into("<HHH", hdr, 0x3A, 64, len(sh), 4)
    data = bytearray(shoff + 64 * len(sh)); data[:64] = hdr; data[TEXT_OFF:TEXT_OFF + TEXT_SIZE] = text
    data[o_sym:o_sym + len(symtab)] = symtab; data[o_str:o_str + len(strtab)] = strtab; data[o_shs:o_shs + len(shstr)] = shstr
    data[shoff:] = b"".join(sh)
    open(path, "wb").write(bytes(data))


def build_window(path, code_size=TEXT_SIZE):
    nstack, nframes = 4, 3
    a = lambda off: CODE_START + off
    S = [  # (pc, stack words, frame-pointer chain)
        (a(0x420), [0, 0, 0, 0], [a(RET["PrepareDraw"]), a(RET["Execute"]), a(RET["BackLoop"])]),   # configure, fp
        (a(0x620), [a(RET["FlushWork"]), 12345, a(RET["PrepareDraw"]), a(RET["Execute"])], []),       # flush_work, scan
        (a(0x120), [0, 0, 0, 0], []),                                                                 # waiting (leaf)
        (a(0x620), [0, a(NOCALL), 0, 0], []),                                                         # unplaced
        (0x1234, [a(RET["Execute"]), 0, 0, 0], []),                                                   # outside, other_work
    ]
    size = 8 * (5 + nstack + nframes)
    h = struct.pack("<13Q", samples.MAGIC, 77, 7, len(S), size, CODE_START, CODE_START + code_size, 9, 25, 0, 0, nstack, nframes)
    body = b"".join(struct.pack(f"<{size // 8}Q", pc, 0, 0, 0, 0, *st, *(fr + [0] * (nframes - len(fr)))) for pc, st, fr in S)
    open(path, "wb").write(h + body)


def main():
    d = tempfile.mkdtemp()
    elf_p, win_p, bad_p = os.path.join(d, "t.elf"), os.path.join(d, "sample-77-0-GPUBack.bin"), os.path.join(d, "sample-77-1-GPUBack.bin")
    build_elf(elf_p); build_window(win_p); build_window(bad_p, TEXT_SIZE + 16)
    e = samples.Elf(elf_p)
    w = samples.read_window(win_p)
    r = samples.analyse(e, w)
    z = r["zones"]
    cli = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(samples.__file__), "samples.py"), "zones",
                          elf_p, win_p, bad_p, "--json"], capture_output=True, text=True)
    cz = json.loads(cli.stdout)
    chk = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(samples.__file__), "samples.py"), "check",
                          elf_p, bad_p], capture_output=True, text=True)
    checks = [
        ("ELF: text and six functions", e.text["size"] == TEXT_SIZE and len(e.starts) == 6),
        ("lookup inside and outside", e.names([e.function(0x350)])[e.function(0x350)] == "Vulkan::RasterizerVulkan::PrepareDraw"
         and e.function(0x750) is None),
        ("call check", e.after_call(RET["Execute"]) and not e.after_call(NOCALL)),
        ("window header", w["pid"] == 77 and w["thread"] == "GPUBack" and w["window"] == 0 and len(w["samples"]) == 5),
        ("matches the ELF", r["matches_elf"] is True),
        ("fp chain on one sample of five", r["fp_chain_share"] == 0.2),
        ("configure from the fp chain", z["configure"] == 0.2),
        ("flush_work from scanned words (innermost zone wins over PrepareDraw)", z["flush_work"] == 0.2),
        ("waiting from the leaf", z["waiting"] == 0.2),
        ("a word not after a call is not a caller: unplaced", z["unplaced"] == 0.2),
        ("a pc outside the code still takes its callers", z["other_work"] == 0.2),
        ("self names the outside pc", dict(r["self"]).get("[outside eboot]") == 0.2),
        ("busy and PrepareDraw shares", r["busy_share"] == 0.6 and r["prepare_draw_share"] == 0.4),
        ("busy among placed samples (review of #92)", r["busy_placed_share"] == round(
            (1 - r["zones"]["unplaced"] - r["zones"]["waiting"]) / (1 - r["zones"]["unplaced"]), 4)
         and r["busy_placed_share"] >= r["busy_share"]),
        ("steps of PrepareDraw", r["steps_of_prepare_draw"]["configure"] == 0.5 and r["steps_of_prepare_draw"]["flush_work"] == 0.5),
        ("inclusive counts a function once a sample", dict(r["inclusive"]).get("VideoCommon::GpuSplit::Execute") == 0.6),
        ("CLI: a window of another build is refused", len(cz) == 2 and "another build" in cz[1].get("error", "")),
        ("check exits 1 on a mismatch", chk.returncode == 1),
    ]
    alpha = os.environ.get("GBB_ALPHA_ELF", "")   # optional: the alpha T186's llvm-pie.elf (with its symbol table)
    if alpha and os.path.exists(alpha):
        A = samples.Elf(alpha)
        names = {}
        for i, raw in enumerate(A.raw):
            if raw in ("_ZN6Vulkan16RasterizerVulkan9FlushWorkEv", "_ZN11VideoCommon8GpuSplit8BackLoopENSt3__110stop_tokenE"):
                names[raw] = i
        got = A.names(list(names.values()))
        checks.append(("alpha ELF: real names, demangled and shortened",
                       sorted(got[i] for i in names.values()) == sorted(["Vulkan::RasterizerVulkan::FlushWork",
                                                                          "VideoCommon::GpuSplit::BackLoop"])))
        pats = {z for z, _ in samples.ZONES["GPUBack"]}
        import re
        shorts = A.names(range(len(A.raw)))
        found = {z for z, p in samples.ZONES["GPUBack"] if any(re.search(p, n) for n in shorts.values())}
        checks.append(("alpha ELF: every GPUBack zone names a real function", found == pats))
        foundg = {z for z, p in samples.ZONES["GPU"] if any(re.search(p, n) for n in shorts.values())}
        checks.append(("alpha ELF: every GPU zone names a real function", foundg == {z for z, _ in samples.ZONES["GPU"]}))
        drains = {n for n in shorts.values() if re.search(dict(samples.ZONES["GPU"])["drain"], n)}
        checks.append(("alpha ELF: no writer wait counted as a drain", not any("Writer" in n or "ListSync" in n for n in drains)))
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    print(f"{len(checks) - len(bad)} of {len(checks)} pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
