"""Batch CR's 12 starts into GHB's runs/GrowingBlackBeans/2026-11-27-<id>/ (repack_c.py's pattern, 27 Nov 2026).

    python3 -I automation/repack_cr.py GHB_CLONE STAGE_DIR
"""
import sys, os, json, shutil, subprocess, pathlib
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
G = pathlib.Path(sys.argv[1]); ST = pathlib.Path(sys.argv[2]); STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K
sys.path.insert(0, str(P / 'automation')); import repack_common as RC
RES = P / 'automation/batch-cr/auto-20261127-070158-cr-01-12'
DATE = '2026-11-27'
_, rsha = K.rules('CR')
LOGS = ('eden_log.txt', 'stderr.log', 'heap.log', 'boot-trace.txt')
CUT = {'runM1CR-01-C1': 'a guest abort inside a socket poll', 'runM1CR-10-C7': 'the present fence not reached',
       'runM1CR-12-C8': 'a thread dump while the shutdown waited'}
HEAD = ("Batch CR, batch C's table reserve out repeated alone (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field "
        f"route c4fada64155f, rules {rsha} in docs/GrowingBlackBeans/batch-cr-rules/, with L7 amendment 2's points 1, 4, 5 and 6). ")
RUN = ("Run on the runner (Vampinity's PR 38 at 31ace18), all 12 in one run on 27 Nov with the whole cache restored before every "
       "start; 12 of 12 back, none in the fast state, 8 eligible controls. The read is in docs/GrowingBlackBeans/batch-cr-memory-2026-11-27.md.")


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
for i, a, n, r in K.plan('CR'):
    d = stage(r); x = K.row(P, d, STK); rows.append((i, r, a, x))
    label = 'control' if a == 'C' else 'table reserve out (EDEN_UP_TABLE_RESERVE removed)'
    if r in CUT:
        close = (f"script done; **the log is cut at the close** ({CUT[r]}, after the script, past the read's window of script_done + 10 s): "
                 "the scorer's control_eligible reads false, and the control counts by L7 amendment 2's point 6 (docs/GrowingBlackBeans/batch-cr-rules/CLOSE-CUTS.md)")
    else:
        close = 'script done; the app closed cleanly'
    note = (f"# {r}, batch CR start {i} of 12: {label} (27 Nov 2026)\n\n- {HEAD}{RUN}\n"
            f"- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written; {close}.\n"
            f"- Field state normal (state-check: median ring words a frame 90-140 s at 110k or more).\n"
            f"- {RC.restore_line(RES, r)}\n- VMA dumps left on the console: {RC.vma(P / r)}.\n- {num(x)}\n")
    pack(d, r, note)
json.dump(rows, open(ST / 'rows.json', 'w'), default=str)
