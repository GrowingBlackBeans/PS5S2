import sys, os, json, shutil, subprocess, pathlib
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
G = pathlib.Path(sys.argv[1]); ST = pathlib.Path(sys.argv[2]); STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K
sys.path.insert(0, '/private/tmp/claude-501/-Users-<user>--claude-spares-spare-p5pQOX/03e246e0-5728-4c39-b28d-863c12687804/scratchpad'); import repack_common as RC
RB = P / 'automation/auto-20261125-081631-b-01-24'
_, rsha = K.rules('B')
LOGS = ('eden_log.txt', 'stderr.log', 'heap.log', 'boot-trace.txt')
ARM = {'C': 'control', 'x': 'reserve floor out (EDEN_GUEST_RESERVE_FLOOR removed)', 'y': 'reserved tables out (EDEN_UP_RESERVE_TABLES removed)', 'z': 'DMA scratch out (EDEN_UP_DMA_SCRATCH_MIB removed)'}
HEAD = ('Batch B, the reserves that act (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, '
        f'rules {rsha} in docs/GrowingBlackBeans/batch-b-rules/ with amendments 1-3). ')
def stage(name, logs_from, meta_from, decl_extra=None):
    d = ST / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in LOGS:
        if (logs_from / f).exists(): shutil.copy(logs_from / f, d / f)
    for f in ('env.txt', 'script.txt', 'declared.json'): shutil.copy(meta_from / f, d / f)
    for c in logs_from.glob('crash-*'): shutil.copy(c, d / c.name)
    if decl_extra:
        j = json.loads((d / 'declared.json').read_text()); j.update(decl_extra); (d / 'declared.json').write_text(json.dumps(j, indent=2) + '\n')
    return d
def num(x):
    return (f"Graphics refusals to script_end {x['refusals']}; largest block at the black {x['black']:,} MiB; {x['u16']:g} s under 16 MiB; "
            f"worst frame after the black {x['worst']:,.0f} ms; load {x['load']:g} s; field walk {x['walk']:.2f} fps; distinct failed shapes {x['shapes']}.")
def pack(d, rid, note):
    el = RC.pack(G, d, rid, note); print(rid, 'control_eligible', el)
plan = K.plan('B')
for i, a, n, r in plan:
    d = stage(r, P / r, P / r); x = K.row(P, d, STK)
    label = 'control' if a == 'C' else ARM[a]
    extra = ''
    if r == 'runM1B-09-C5': extra = '\n- **Not an eligible control:** its log stops just after the quit (`end_kind log_cut`): the close was not captured. Left out of the read; 11 eligible controls remain. The rules ask for a start that does not count to be rerun at the end; it was not (see the read).'
    if r in ('runM1B-04-Y1', 'runM1B-14-X3'): extra = '\n- **Log cut after the quit** (`end_kind log_cut`), as C5: the close was not captured. An arm start keeps its count after script_end, so it is read.'
    extra += f"\n- {RC.restore_line(RB, r)}\n- VMA dumps left on the console: {RC.vma(P / r)}."

    note = (f"# {r}, batch B start {i} of 24: {label} (25 Nov 2026)\n\n- {HEAD}Run on the runner (Vampinity's PR 38 at 31ace18), all 24 in one run "
            f"with the whole cache restored before every start; 24 of 24 back, 11 eligible controls. The read is in docs/GrowingBlackBeans/batch-b-memory-2026-11-25.md.\n"
            f"- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written; script done.{extra}\n- {num(x)}\n")
    pack(d, r, note)
# try 1: by hand, set aside (amendment 1)
for r in ('runM1B-01-C1', 'runM1B-02-X1', 'runM1B-03-C2', 'runM1B-04-Y1'):
    src = P / 'batch-b-try1' / r; d = stage(r + '-try1', src, src); x = K.row(P, d, STK)
    i, a = next((i, a) for i, a, n, rr in plan if rr == r)
    note = (f"# {r}-try1, batch B try 1, start {i}: {'control' if a == 'C' else ARM[a]} (25 Nov 2026), set aside\n\n- {HEAD}\n"
            "- **Not read.** Try 1 ran by hand on 25 Nov and was stopped after start 4 so that the batch could run on the runner; "
            "the batch restarted from start 1 (amendment 1). Kept and posted under its own id, as the rules ask for starts already back.\n"
            f"- Boot {'warm' if x['warm'] else 'NOT warm'}; {'completed' if x['ok'] else 'not completed'}.\n- Run by hand, not on the runner: no runner restore record. VMA dumps left on the console: {RC.vma(src)}.\n- {num(x)}\n")
    pack(d, r + '-try1', note)
# the runner's first start 1, without the cache restore (amendment 3)
src = P / 'automation/auto-20261125-075820-b-01/run3-runM1B-01-C1'
d = stage('runM1B-01-C1-nowarm', src, P / 'runM1B-01-C1', {'intended_cache': 'warm', 'not_counted': 'run without the whole-cache restore (amendment 3)'})
x = K.row(P, d, STK)
note = (f"# runM1B-01-C1-nowarm, batch B restart, the runner's first start 1, control (25 Nov 2026), not counted\n\n- {HEAD}\n"
        "- **Not read.** The runner ran it without `--warm-copy`, so the whole cache was not restored before it, as the rules require. "
        "It booted on the cache the console had. The batch then ran all 24 starts in one run with the restore (amendment 3).\n"
        f"- Boot: {'warm by the boot numbers' if x['warm'] else 'not warm'}; {'completed' if x['ok'] else 'not completed'}.\n- Whole-cache restore: none (the reason it is not counted). VMA dumps left on the console: {RC.vma(src)}.\n- {num(x)}\n")
pack(d, 'runM1B-01-C1-nowarm', note)
