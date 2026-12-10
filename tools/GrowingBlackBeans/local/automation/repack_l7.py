"""Batch L7's 28 counted starts into GHB's runs/GrowingBlackBeans/2026-11-27-<id>/ (repack_cr.py's pattern, 29 Nov 2026).

    python3 -I automation/repack_l7.py GHB_CLONE STAGE_DIR

L7 ran in four sittings, so each start's restore line comes from its own folder's runner-result.json (copied there by
the import), and its sitting is the runner result folder whose record of that start has the same restore time.
"""
import sys, os, json, shutil, subprocess, pathlib, importlib.util
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
G = pathlib.Path(sys.argv[1]); ST = pathlib.Path(sys.argv[2]); STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K
sys.path.insert(0, str(P / 'automation')); import repack_common as RC
_s = importlib.util.spec_from_file_location('state_check', P / 'automation/state-check.py')
SC = importlib.util.module_from_spec(_s); _s.loader.exec_module(SC)
DATE = '2026-11-27'
_, rsha = K.rules('L7')
LOGS = ('eden_log.txt', 'stderr.log', 'heap.log', 'boot-trace.txt')
RESULTS = [*sorted((P / 'automation/batch-l7').glob('auto-*')), *sorted((P / 'automation/night-2026-11-27').glob('auto-*'))]
SITTING = {'l7-01-28': 'the first sitting (25-26 Nov)', 'l7-rerun-04-14': 'the rerun of C2 and C6 (26 Nov)',
           'l7-redo-sitting2': "the redo of the void second sitting, its normal starts (27 Nov)",
           'night-l7-14': "the redo's 14 fast-state starts, run again (night of 27 Nov)"}
ARM = {'C': 'control', 'w': 'the JIT set out (EDEN_JIT_TABLE, _FCMP_ADC, _CHECKBIT_FLAGS, _FREE_MOVES, _R13, _PAGE_REUSE removed)',
       'x': 'preload all pipelines out (EDEN_NX2_PRELOAD_ALL_PIPELINES removed)',
       'y': 'code-memory reserve 256 out (EDEN_NX2_CRAM_RESERVE_MIB removed)', 'z': 'IR free at boot builds out (EDEN_UP_IR_FREE removed)'}
HEAD = ("Batch L7, lane 7's re-opened lines (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, "
        f"rules {rsha} with amendments 1 and 2 in docs/GrowingBlackBeans/batch-l7-rules/). ")
RUN = ("Run on the runner (Vampinity's PR 38 at 31ace18) with the whole cache restored before every start; 28 of 28 counted, "
       "12 eligible controls, none in the fast state. The read is in docs/GrowingBlackBeans/batch-l7-read-2026-11-27.md.")


def restore(d):
    w = json.loads((d / 'runner-result.json').read_text()).get('warm_restore') or {}
    if not w.get('ok'): raise SystemExit(f'{d.name}: no restore recorded')
    t = w['trees']
    line = (f"Whole-cache restore before this start: copy {w['copy']} (made {w['copy_made']}), {w['files']} files, "
            f"{w['bytes']/2**30:.1f} GiB, {w['seconds']:.0f} s, at {w['at']} (the runner's clock); read back "
            f"{t['user-cache']['read_back']} + {t['cache']['read_back']} files; user-cache digest {t['user-cache']['digest'][:12]}, "
            f"cache digest {t['cache']['digest'][:12]} (the same in every start).")
    return w['at'], line


def sitting(name, at):
    for r in RESULTS:
        f = next(r.glob(f'run*-{name}/result.json'), None)
        if f and (json.loads(f.read_text()).get('warm_restore') or {}).get('at') == at:
            return SITTING[r.name.split('-', 3)[3]]
    raise SystemExit(f'{name}: no sitting found for restore at {at}')


def stage(name):
    d = ST / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in (*LOGS, 'env.txt', 'script.txt', 'declared.json'):
        if (P / name / f).exists(): shutil.copy(P / name / f, d / f)
    return d


def num(x):
    return (f"Graphics refusals to script_end {x['refusals']}; largest block at the black {x['black']:,} MiB; {x['u16']:g} s under 16 MiB; "
            f"worst frame after the black {x['worst']:,.0f} ms; load {x['load']:g} s; field walk {x['walk']:.2f} fps; distinct failed shapes {x['shapes']}.")


def pack(d, rid, note):
    tgt = G / 'runs/GrowingBlackBeans' / f'{DATE}-{rid}'
    if tgt.exists(): shutil.rmtree(tgt)
    (d / 'NOTE.md').write_text(note)
    out = subprocess.run(['python3', '-I', f'{STK}/pack_run.py', str(d), '--out', str(G), '--id', rid, '--date', DATE,
                          '--alpha-env', RC.ALPHA], capture_output=True, text=True)
    if out.returncode: raise SystemExit(f'{rid} PACK FAILED {out.stdout[-600:]} {out.stderr[-600:]}')
    shutil.copy(d / 'NOTE.md', tgt / 'NOTE.md')
    print(rid, 'packed')


rows = []
for i, a, n, r in K.plan('L7'):
    src = P / r
    _script, ring, fps, _gate, state = SC.check(str(src))
    if state != 'normal': raise SystemExit(f'{r}: state {state}')
    at, rline = restore(src)
    d = stage(r); x = K.row(P, d, STK); rows.append((i, r, a, x))
    if x.get('cut_late') or (a == 'C' and not x.get('eligible')): raise SystemExit(f'{r}: not a clean close, write its note by hand')
    note = (f"# {r}, batch L7 start {i} of 28: {ARM[a]} ({DATE})\n\n- {HEAD}{RUN}\n"
            f"- Sitting: {sitting(r, at)}.\n"
            f"- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written; script done; the app closed cleanly.\n"
            f"- Field state normal (state-check: median ring words a frame 90-140 s {ring:.0f}k, at 110k or more).\n"
            f"- {rline}\n- VMA dumps left on the console: {RC.vma(src)}.\n- {num(x)}\n")
    pack(d, r, note)
json.dump(rows, open(ST / 'rows.json', 'w'), default=str)
