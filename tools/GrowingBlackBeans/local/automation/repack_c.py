import sys, os, json, shutil, subprocess, pathlib
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
G = pathlib.Path(sys.argv[1]); ST = pathlib.Path(sys.argv[2]); STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K
sys.path.insert(0, '/private/tmp/claude-501/-Users-<user>--claude-spares-spare-p5pQOX/03e246e0-5728-4c39-b28d-863c12687804/scratchpad'); import repack_common as RC
RC_R = P / 'automation/auto-20261125-133346-c-01-28'
_, rsha = K.rules('C')
LOGS = ('eden_log.txt', 'stderr.log', 'heap.log', 'boot-trace.txt')
ARM = {'w': 'table reserve out (EDEN_UP_TABLE_RESERVE removed)', 'x': 'scratch release out (EDEN_AREA_CHANGE_SCRATCH_RELEASE removed)',
       'y': 'keep arenas out (EDEN_HEAP_KEEP_ARENAS removed)', 'z': 'report thread out (EDEN_MEMORY_REPORT_THREAD removed)'}
HEAD = ('Batch C, the memory parts handed over by Vampinity on 25 Nov (alpha T186 01.219.028, base PS5 13.60, handheld 1x, '
        f'warm field route c4fada64155f, rules {rsha} in docs/GrowingBlackBeans/batch-c-rules/). ')
RUN = ("Run on the runner (Vampinity's PR 38 at 31ace18), all 29 in one run with the whole cache restored before every start; "
       "28 of 28 back, 12 eligible controls. The read is in docs/GrowingBlackBeans/batch-c-memory-2026-11-25.md.")
def stage(name):
    d = ST / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in (*LOGS, 'env.txt', 'script.txt', 'declared.json'):
        if (P / name / f).exists(): shutil.copy(P / name / f, d / f)
    return d
def num(x):
    return (f"Graphics refusals to script_end {x['refusals']}; largest block at the black {x['black']:,} MiB; {x['u16']:g} s under 16 MiB; "
            f"worst frame after the black {x['worst']:,.0f} ms; load {x['load']:g} s; field walk {x['walk']:.2f} fps; distinct failed shapes {x['shapes']}.")
rows = []
def pack(d, rid, note):
    el = RC.pack(G, d, rid, note); print(rid, 'control_eligible', el)
for i, a, n, r in K.plan('C'):
    d = stage(r); x = K.row(P, d, STK); rows.append((i, r, a, x))
    label = 'control' if a == 'C' else ARM[a]
    note = (f"# {r}, batch C start {i} of 28: {label} (25 Nov 2026)\n\n- {HEAD}{RUN}\n"
            f"- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written; script done; the app closed cleanly.\n- {RC.restore_line(RC_R, r)}\n- VMA dumps left on the console: {RC.vma(P / r)}.\n- {num(x)}\n")
    pack(d, r, note)
r = 'runM1C-29-PROBE'; d = stage(r); x = K.row(P, d, STK)
note = (f"# {r}, batch C start 29: the waits probe (25 Nov 2026), not read with C\n\n- {HEAD}{RUN}\n"
        "- The control env plus `EDEN_UP_FAULT_LOG=1`, log-only on this control (GPU_READ_THROUGH=2 and FAULT_RESERVE=1 already turn the fault path on). "
        "Not a control, not read for numbers: it decides batch D (`waits.py`, beside the rules).\n"
        "- Two guest-write waits, both on the cpu-jit thread near 175 s, 2 and 95 ms, both got a block. No JIT commit or new-handler wait in it.\n"
        f"- Boot warm; script done.\n- {RC.restore_line(RC_R, r)}\n- VMA dumps left on the console: {RC.vma(P / r)}.\n- {num(x)}\n")
pack(d, r, note)
json.dump([(i, r, a, x) for i, r, a, x in rows], open(ST / 'rows.json', 'w'), default=str)
