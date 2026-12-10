"""Batches DG and I1 into GHB's runs/GrowingBlackBeans/<date>-<id>/ (repack_l6.py copied, 4 Dec 2026).

    python3 -I automation/repack_dg_i1.py GHB_CLONE STAGE_DIR DATE --batch DG|I1|9B|RT|L5|9C|L5S1|L5S2

DG: date 2026-12-03 (start 1), three sittings, the cs1 boot; the three crashed controls get their note from the
runner's crash record. I1: 2026-12-04, the rerun sitting only (the void first sitting is not packed).
Below: repack_l6.py's own notes.

    python3 -I automation/repack_l6.py GHB_CLONE STAGE_DIR DATE [--runs DIR] [--only runM1L4S-NN-.. ...]

DATE is the local date of start 1 (the night's start: L4 packed under 29 Nov for the night of 29-30 Nov). --runs is
where the runM1L4S folders are (PKG at the top level; sessions/<date>/runs once filed). --only packs just those
starts, for a re-pack or a try. --batch L4B is kept to test this script against L4B's notes already in GHB
(PR #54): the same text must come out, apart from the head line.

The GHB clone must have tools/ checked out (the packer imports tools/pack-run.py): in a sparse clone,
`git sparse-checkout add tools`, and stage with `git add --sparse`. Audit after (TECHNICAL.md, 22 Nov and 25 Nov).
Stops at the first start whose note it can't write from the logs: a crash, a start not completed, a control not
eligible, a start without its restore, a FAST start. Write those notes by hand.
"""
import argparse, importlib.util, json, os, pathlib, shutil, subprocess, sys
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K  # noqa: E402
sys.path.insert(0, str(P / 'automation')); import repack_common as RC  # noqa: E402
_s = importlib.util.spec_from_file_location('state_check', P / 'automation/state-check.py')
SC = importlib.util.module_from_spec(_s); _s.loader.exec_module(SC)
LOGS = ('eden_log.txt', 'stderr.log', 'heap.log', 'boot-trace.txt')

OUT = lambda s: s + ' removed'
BATCH = {
    'DG': dict(n=19, folder='batch-dg-rules', read='docs/GrowingBlackBeans/batch-dg-read-2026-12-04.md',
               what="D's guest-write-wait G on the clean seed",
               sittings="three sittings (starts 1-2 on 3 Dec; 4-16 and 3 the night of 3-4 Dec; 17-19 on 4 Dec, amendment 3)",
               boot="Boot from the clean seed (cs1): 80,770 known, 0 records read, Total Pipeline Count 0, no driver pipeline cache loaded; settings as written.",
               arm={'C': 'control', 'g': OUT("g: EDEN_UP_GUEST_WRITE_WAIT_MS=10000 (a guest write waits the 2 s default instead: D's G)")}),
    'I1': dict(n=18, folder='batch-i1-rules', read='docs/GrowingBlackBeans/batch-i1-read-2026-12-04.md',
               what="three log-only instruments",
               sittings="one sitting (4 Dec, the rerun under amendment 2; the first sitting's gate misses are not packed)",
               boot="Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written.",
               arm={'C': 'control', 'p': 'p: EDEN_UP_CPU_PAIR_PROBE=1 added', 'l': 'l: EDEN_UP_LISTWAIT_STATS=1 added',
                    's': 's: EDEN_UP_GPU_PASS_TIME=1 added (frame shape, game speed, load census, per-pass GPU time)'}),
    '9B': dict(n=16, folder='batch-9b-rules', read='docs/GrowingBlackBeans/batch-9b-read-2026-12-04.md',
               what="every same-store quiet line off together (n), and TRUST_COPY alone (t)",
               sittings="one sitting (4 Dec, the balanced order of amendment 1)",
               arm={'C': 'control',
                    'n': OUT("n: the 38 same-store lines phase 4 called quiet, all at once (the list is in the rules and in env.txt's header)"),
                    't': OUT('t: GBB_TRUST_COPY alone')}),
    'RT': dict(n=12, folder='batch-rt-rules', read='docs/GrowingBlackBeans/batch-rt-read-2026-12-05.md',
               what="the memory report thread out alone (a confirm of 9B's after-the-black stall)",
               sittings="one sitting (5 Dec, sitting 2; sitting 1 loaded the wrong save and is not packed)",
               arm={'C': 'control', 'z': OUT('z: MEMORY_REPORT_THREAD alone (=1)')}),
    'L5': dict(n=32, folder='batch-l5-rules', read='docs/GrowingBlackBeans/batch-l5-read-2026-12-07.md',
               what="lane 5's memory and runtime mixes, each on its own title-built store, against a store control s",
               sittings="one sitting (7 Dec, 378 minutes)",
               arm={'C': 'control',
                    'm': ("m: the memory mix (STREAM_RING_MIB, TC_SCRATCH_KEEP_MIB, NX2_TRANSCODE_KEEP_MIB, GMMU_SPARSE, PS5_LAZY_PRESENT, VMA_BLOCK_MIB) removed, on its own store l5-m"),
                    'r': ("r: the runtime mix (NX2_RESNAPSHOT, NX2_DOWNLOAD_GUARDS, UP_FRITCHII_GRHAND, NX2_TRANSCODE_THREADS, NX2_PIPELINE_WORKERS) removed, on its own store l5-r"),
                    's': 's: the store control, the control env unchanged on its own title-built store l5-s'}),
    'L5S1': dict(n=32, folder='batch-l5s-rules', read='docs/GrowingBlackBeans/batch-l5s1-read-2026-12-09.md',
                 what="lane 5's moved mixes split into single lines, each on its own title-built store: sitting 1, m1 and m2 against the store control s",
                 sittings="one sitting (the night of 8-9 Dec, 373 minutes)",
                 arm={'C': 'control',
                      'a': OUT("a: m1, EDEN_STREAM_RING_MIB alone") + ", on its own store l5s-m1",
                      'b': OUT("b: m2, EDEN_TC_SCRATCH_KEEP_MIB alone") + ", on its own store l5s-m2",
                      's': 's: the store control, the control env unchanged on its own title-built store l5-s'}),
    'L5S2': dict(n=36, folder='batch-l5s-rules', read='docs/GrowingBlackBeans/batch-l5s2-read-2026-12-10.md',
                 what="lane 5's moved mixes split into single lines, each on its own title-built store: sitting 2 (amendment 1), m3, m4 and m5 against the store control s",
                 sittings="one sitting (the night of 9-10 Dec, 419 minutes)",
                 arm={'C': 'control',
                      'a': OUT("a: m3, EDEN_NX2_TRANSCODE_KEEP_MIB alone") + ", on its own store l5s-m3",
                      'b': OUT("b: m4, EDEN_GMMU_SPARSE alone") + ", on its own store l5s-m4",
                      'd': OUT("d: m5, EDEN_PS5_LAZY_PRESENT alone") + ", on its own store l5s-m5",
                      's': 's: the store control, the control env unchanged on its own title-built store l5-s'}),
    '9C': dict(n=16, folder='batch-9c-rules', read='docs/GrowingBlackBeans/batch-9c-read-2026-12-08.md',
               what="the 25 memory lines phase 4 called quiet handheld, off together, docked (q)",
               sittings="two plans in one sitting (8 Dec: start 1 alone to check the docked boot, then 2-16)", console='docked 1x',
               arm={'C': 'control',
                    'q': OUT("q: the 25 memory lines phase 4 called quiet handheld, all at once (the list is in the rules and in env.txt's header)")}),
    'L6': dict(n=12, folder='batch-l6-rules', read='docs/GrowingBlackBeans/batch-l6-read-2026-12-03.md', what="lane 6c's kernel resource cap out alone",
               arm={'C': 'control', 'w': OUT('w: the kernel resource cap alone (KERNEL_RESOURCE_MIB=8)')}),
    'L4P': dict(n=36, folder='batch-l4p-rules', read='docs/GrowingBlackBeans/batch-l4p-read-2026-12-02.md', what="lane 4's six partner units alone",
                arm={'C': 'control',
                     'a': OUT('a: the memory gate alone (PIPELINE_MEMORY_GATE_MIB, _MS, _WORKERS)'),
                     'b': OUT('b: keep boot pipelines alone (UP_KEEP_BOOT_PIPELINES, _FLOOR_MIB)'),
                     'd': OUT('d: UP_FIRST_START_LIST_WRITE alone'),
                     'e': OUT('e: UP_DRIVER_CACHE_EVERY alone'),
                     'f': OUT('f: UP_IR_FREE_RUNTIME alone'),
                     'g': OUT('g: UP_FRITCHII_WIDEAFF alone')}),
    'L7W': dict(n=36, folder='batch-l7w-rules', read='docs/GrowingBlackBeans/batch-l7w-read-2026-12-02.md', what="the JIT set's six lines alone",
                arm={'C': 'control',
                     'a': OUT('a: JIT_TABLE alone (the direct page table; page reuse stops acting with it)'),
                     'b': OUT('b: JIT_FCMP_ADC alone'),
                     'd': OUT('d: JIT_CHECKBIT_FLAGS alone'),
                     'e': OUT('e: JIT_FREE_MOVES alone'),
                     'f': OUT('f: JIT_R13 alone'),
                     'g': OUT('g: JIT_PAGE_REUSE alone')}),
    'L4S': dict(n=44, folder='batch-l4s-rules', read='docs/GrowingBlackBeans/batch-l4s-read-2026-12-01.md', what="lane 4's singles",
                arm={'C': 'control',
                     'a': OUT('a: thread placement alone (PS5_PIN, PS5_PLACE)'),
                     'b': OUT('b: UP_OOT_POLL_BACKOFF alone'),
                     'd': OUT('d: JIT_DISPATCH_BITS alone'),
                     'e': OUT('e: UP_TC_SHORT_COLLECT alone'),
                     'f': OUT('f: UP_TC_OOM_SPARE_FRAMES alone'),
                     'g': OUT('g: MESA_SHADER_CACHE_MAX_SIZE alone'),
                     'j': OUT('j: RADV_PS5_DISK_CACHE_PUT_NEW alone'),
                     'k': OUT('k: UP_STALE_TARGETS alone')}),
    # test only: L4B as repack_l4.py packed it (30 Nov), to check this script's notes against PR #54's
    'L4B': dict(n=44, folder='batch-l4b-rules', read='docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md', what="lane 4's second mix",
                arm={'C': 'control',
                     'a': OUT('group a: PIPELINE_MEMORY_GATE_MIB/_MS/_WORKERS, RADV_PS5_DISK_CACHE_ZLIB_LEVEL, NX2_RADV_MESH_COMPUTE_LATE_DEREFS, UP_AREA_BUDGET'),
                     'b': OUT('group b: PS5_PIN/PS5_PLACE, UP_PREP_UNREAD_HANDLE, RADV_PS5_DISK_CACHE_DRAIN_EXIT, UP_OOT_POLL_BACKOFF'),
                     'd': OUT('group d: JIT_DISPATCH_BITS, UP_FIRST_START_LIST_WRITE, UP_DRIVER_CACHE_EVERY, UP_TC_SHORT_COLLECT'),
                     'e': OUT('group e: UP_TC_OOM_SPARE_FRAMES, UP_IR_FREE_RUNTIME, MESA_SHADER_CACHE_MAX_SIZE, UP_FRITCHII_WIDEAFF'),
                     'f': OUT('group f: UP_KEEP_BOOT_PIPELINES/_FLOOR_MIB, RADV_PS5_DISK_CACHE_SKIP_KNOWN, UP_OOT_FAST_LOOKUP, JIT_CACHE_MIB'),
                     'g': OUT('group g: UP_SHADER_REMOVAL_REFRESH, RADV_PS5_DISK_CACHE_PUT_NEW, UP_STALE_TARGETS'),
                     'h': OUT('h: NX2_OOT_DYNAMIC_FPS alone (the game\'s own fixed frame step)'),
                     'j': OUT('j: NX2_TRANSCODE_WAIT alone')}),
}


def num(x):
    f = lambda k, fmt: 'none (not measured)' if x[k] is None else format(x[k], fmt)
    return (f"Graphics refusals to script_end {x['refusals']}; largest block at the black {f('black', ',')} MiB; {f('u16', 'g')} s under 16 MiB; "
            f"worst frame after the black {f('worst', ',.0f')} ms; load {f('load', 'g')} s; field walk {f('walk', '.2f')} fps; distinct failed shapes {x['shapes']}.")


def boot_of(b, a, B):
    """7 Dec (L5): an arm on its own store boots that store, exactly as its proof start did."""
    if (b, a) in K.STORE_ARM:
        w = K.store_boots(b)[a]
        return (f"Boot from its own store {w['copy']}: {w['shader_store']} reused, {w['pipelines_known']:,} known, {w['left_to_prepare']} left, "
                f"{w['own_records']} record read ({w['own_records']} own), Total Pipeline Count {w['total_pipeline_count']}, as its proof start; settings as written.")
    return B.get('boot', 'Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written.')


def stage(ST, src, name):
    d = ST / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in (*LOGS, 'env.txt', 'script.txt', 'declared.json'):
        if (src / f).exists(): shutil.copy(src / f, d / f)
    return d


def pack(G, d, rid, note, date):
    tgt = G / 'runs/GrowingBlackBeans' / f'{date}-{rid}'
    if tgt.exists(): shutil.rmtree(tgt)
    (d / 'NOTE.md').write_text(note)
    out = subprocess.run(['python3', '-I', f'{STK}/pack_run.py', str(d), '--out', str(G), '--id', rid, '--date', date,
                          '--alpha-env', RC.ALPHA], capture_output=True, text=True)
    if out.returncode: raise SystemExit(f'{rid} PACK FAILED {out.stdout[-600:]} {out.stderr[-600:]}')
    shutil.copy(d / 'NOTE.md', tgt / 'NOTE.md')
    print(rid, 'packed')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ghb'); ap.add_argument('stage'); ap.add_argument('date')
    ap.add_argument('--runs'); ap.add_argument('--only', nargs='*'); ap.add_argument('--batch', default='L6')
    A = ap.parse_args(); b = A.batch; B = BATCH[b]
    G, ST = pathlib.Path(A.ghb), pathlib.Path(A.stage); O = pathlib.Path(A.runs) if A.runs else P
    assert (G / 'tools/pack-run.py').exists(), 'the GHB clone has no tools/ checked out: git sparse-checkout add tools'
    _, rsha = K.rules(b)
    head = (f"Batch {b}, {B['what']} (alpha T186 01.219.028, base PS5 13.60, {B.get('console', 'handheld 1x')}, warm field route c4fada64155f, "
            f"rules {rsha} in docs/GrowingBlackBeans/{B['folder']}/). Run on the runner (Vampinity's PR 38 at 31ace18), "
            f"{B.get('sittings', 'one sitting (' + A.date + ')')}, with the whole cache restored before every start. The read is in {B['read']}.")
    rows = []
    for i, a, n, r in K.plan(b):
        if A.only and r not in A.only: continue
        src = O / r
        _script, ring, fps, _gate, state = SC.check(str(src))
        res = json.loads((src / 'runner-result.json').read_text())
        crashed = res.get('ending') == 'crash'
        if state != 'normal' and not crashed: raise SystemExit(f'{r}: state {state}')
        w = res.get('warm_restore') or {}
        if not w.get('ok'): raise SystemExit(f'{r}: no restore recorded')
        t = w['trees']
        rline = (f"Whole-cache restore before this start: copy {w['copy']} (made {w['copy_made']}), {w['files']} files, "
                 f"{w['bytes']/2**30:.1f} GiB, {w['seconds']:.0f} s, at {w['at']} (the runner's clock); read back "
                 f"{t['user-cache']['read_back']} + {t['cache']['read_back']} files; user-cache digest {t['user-cache']['digest'][:12]}, "
                 f"cache digest {t['cache']['digest'][:12]} (the same in every start from this copy).")
        d = stage(ST, src, r); x = K.row(P, src, STK)  # src: cut_late needs runner-warm-note.json (1 Dec)
        if b in K.CUT_CLOSE_OK and a == 'C' and x['cut_late']: x['eligible'] = True
        if b == 'DG' and a == 'C':  # K.row asks for a warm boot; DG boots cs1 by design, so take K.start's call (the read's)
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): K.start(P, 'DG', O, i, STK)
            x['eligible'] = 'eligible control True' in buf.getvalue()
        rows.append((b, i, r, a, x))
        if crashed:
            end = (f"Crashed {res.get('elapsed') or res.get('seconds')} s into the start, during the clean seed's load (after the gate at line 92): "
                   f"{res['detail']}. The same address and code location in all three crashed controls. By amendment 3 it "
                   f"stays in the batch and isn't an eligible control.")
            nums = "No numbers: the start crashed before the script ended."
        elif b == 'L7W' and r == 'runM1L7W-07-C3':
            end = ("The script stopped when the WAIT at the gate timed out: EDEN_TEST wait_timeout line=92 at 174.7 s, the field "
                   "minimap never gone in 60 looks, so the last push over the bridge missed the gate and the load never began. "
                   "The game was still running (about 28 fps at the end); no crash, no hang, the script's own file (script=). "
                   "The field walk never ended, so by the rules this control doesn't count for the six numbers; 11 controls remain.")
            nums = "No numbers: the route missed the gate."
        elif b == 'L4B' and a == 'h':
            end = ("The script stopped when a WAIT timed out at 288 s: EDEN_TEST steer_timeout line=57 at about 240 s, point 1 of 11, "
                   "the player seen on the minimap 4 times in 299 looks. The game was still running (about 18 fps); no crash, no hang. "
                   "The field walk stalled at its first point and its window never completed, so none of the six numbers exist for this start: by the rules a hold.")
            nums = "No numbers: the route was lost at the field walk's first point."
        else:
            if not x.get('ok'): raise SystemExit(f'{r}: not completed, write its note by hand')
            if a == 'C' and not x.get('eligible'): raise SystemExit(f'{r}: control not eligible, write its note by hand')
            # 9 Dec (review of #95): an arm start cut at the close was written "closed cleanly"; ask the scorer, not the role
            cut = x.get('end_kind') == 'log_cut'
            end = ("Script done; the log was cut during the close, after every window (counts: amendment 2)." if a == 'C' and x['cut_late']
                   else "Script done; the log was cut at the close (the scorer reads end_kind log_cut); every window closes before the cut, so the numbers are complete." if a != 'C' and cut
                   else "Script done; the app closed cleanly.")
            nums = num(x)
        note = (f"# {r}, batch {b} start {i} of {B['n']}: {B['arm'][a]} ({A.date})\n\n- {head}\n"
                f"- {boot_of(b, a, B)} {end}\n"
                f"- Field state normal (state-check: median ring words a frame 90-140 s {ring:.0f}k).\n"
                f"- {rline}\n- VMA dumps left on the console: {RC.vma(src)}.\n- {nums}\n")
        pack(G, d, r, note, A.date)
    json.dump(rows, open(ST / 'rows.json', 'w'), default=str)


if __name__ == '__main__':
    main()
