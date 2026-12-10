"""Batches L4 and L4B (lane 4's two mixes) into GHB's runs/GrowingBlackBeans/<date>-<id>/ (repack_l7.py's pattern, 30 Nov 2026).

    python3 -I automation/repack_l4.py GHB_CLONE STAGE_DIR

One runner sitting each (L4: night of 29-30 Nov; L4B: 30 Nov). Arm h of L4B lost the route at the field walk's first
point in all four starts: its notes say so and carry no numbers, as the read does.
"""
import sys, os, json, shutil, subprocess, pathlib, importlib.util
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
G = pathlib.Path(sys.argv[1]); ST = pathlib.Path(sys.argv[2]); STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K
sys.path.insert(0, str(P / 'automation')); import repack_common as RC
_s = importlib.util.spec_from_file_location('state_check', P / 'automation/state-check.py')
SC = importlib.util.module_from_spec(_s); _s.loader.exec_module(SC)
LOGS = ('eden_log.txt', 'stderr.log', 'heap.log', 'boot-trace.txt')

OUT = lambda s: s + ' removed'
BATCH = {
    'L4': dict(date='2026-11-29', n=40, folder='batch-l4-rules', read='docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md',
               sitting='one sitting, night of 29-30 Nov',
               arm={'C': 'control',
                    'p': OUT('group p: UP_PREP_UNREAD_HANDLE, UP_DRIVER_CACHE_EVERY, UP_AREA_BUDGET, UP_OOT_FAST_LOOKUP'),
                    'q': OUT('group q: PIPELINE_MEMORY_GATE_MIB/_MS/_WORKERS, MESA_SHADER_CACHE_MAX_SIZE, UP_STALE_TARGETS, UP_OOT_POLL_BACKOFF'),
                    'r': OUT('group r: UP_SHADER_REMOVAL_REFRESH, RADV_PS5_DISK_CACHE_SKIP_KNOWN, UP_TC_SHORT_COLLECT, PS5_PIN/PS5_PLACE'),
                    's': OUT('group s: UP_KEEP_BOOT_PIPELINES/_FLOOR_MIB, RADV_PS5_DISK_CACHE_PUT_NEW, UP_TC_OOM_SPARE_FRAMES, JIT_DISPATCH_BITS'),
                    't': OUT('group t: UP_FIRST_START_LIST_WRITE, RADV_PS5_DISK_CACHE_ZLIB_LEVEL, UP_FRITCHII_WIDEAFF'),
                    'u': OUT('group u: UP_IR_FREE_RUNTIME, JIT_CACHE_MIB, NX2_RADV_MESH_COMPUTE_LATE_DEREFS, RADV_PS5_DISK_CACHE_DRAIN_EXIT'),
                    'v': OUT('v: NUP_CACHE_MIB (the unpacked-file cache cap of 32 MiB)')}),
    'L4B': dict(date='2026-11-30', n=44, folder='batch-l4b-rules', read='docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md',
                sitting='one sitting, 30 Nov',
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


def stage(name):
    d = ST / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for f in (*LOGS, 'env.txt', 'script.txt', 'declared.json'):
        if (P / name / f).exists(): shutil.copy(P / name / f, d / f)
    return d


def pack(d, rid, note, date):
    tgt = G / 'runs/GrowingBlackBeans' / f'{date}-{rid}'
    if tgt.exists(): shutil.rmtree(tgt)
    (d / 'NOTE.md').write_text(note)
    out = subprocess.run(['python3', '-I', f'{STK}/pack_run.py', str(d), '--out', str(G), '--id', rid, '--date', date,
                          '--alpha-env', RC.ALPHA], capture_output=True, text=True)
    if out.returncode: raise SystemExit(f'{rid} PACK FAILED {out.stdout[-600:]} {out.stderr[-600:]}')
    shutil.copy(d / 'NOTE.md', tgt / 'NOTE.md')
    print(rid, 'packed')


rows = []
for b, B in BATCH.items():
    _, rsha = K.rules(b)
    head = (f"Batch {b}, lane 4's {'first' if b == 'L4' else 'second'} mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, "
            f"warm field route c4fada64155f, rules {rsha} in docs/GrowingBlackBeans/{B['folder']}/). Run on the runner (Vampinity's "
            f"PR 38 at 31ace18), {B['sitting']}, with the whole cache restored before every start. The read of both mixes is in {B['read']}.")
    for i, a, n, r in K.plan(b):
        src = P / r
        _script, ring, fps, _gate, state = SC.check(str(src))
        if state != 'normal': raise SystemExit(f'{r}: state {state}')
        w = json.loads((src / 'runner-result.json').read_text()).get('warm_restore') or {}
        if not w.get('ok'): raise SystemExit(f'{r}: no restore recorded')
        t = w['trees']
        rline = (f"Whole-cache restore before this start: copy {w['copy']} (made {w['copy_made']}), {w['files']} files, "
                 f"{w['bytes']/2**30:.1f} GiB, {w['seconds']:.0f} s, at {w['at']} (the runner's clock); read back "
                 f"{t['user-cache']['read_back']} + {t['cache']['read_back']} files; user-cache digest {t['user-cache']['digest'][:12]}, "
                 f"cache digest {t['cache']['digest'][:12]} (the same in every start).")
        d = stage(r); x = K.row(P, d, STK); rows.append((b, i, r, a, x))
        if b == 'L4B' and a == 'h':
            end = ("The script stopped when a WAIT timed out at 288 s: EDEN_TEST steer_timeout line=57 at about 240 s, point 1 of 11, "
                   "the player seen on the minimap 4 times in 299 looks. The game was still running (about 18 fps); no crash, no hang. "
                   "The field walk stalled at its first point and its window never completed, so none of the six numbers exist for this start: by the rules a hold.")
            nums = "No numbers: the route was lost at the field walk's first point."
        else:
            if not x.get('ok'): raise SystemExit(f'{r}: not completed, write its note by hand')
            if a == 'C' and not x.get('eligible'): raise SystemExit(f'{r}: control not eligible, write its note by hand')
            end = "Script done; the app closed cleanly."
            nums = num(x)
        note = (f"# {r}, batch {b} start {i} of {B['n']}: {B['arm'][a]} ({B['date']})\n\n- {head}\n"
                f"- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. {end}\n"
                f"- Field state normal (state-check: median ring words a frame 90-140 s {ring:.0f}k).\n"
                f"- {rline}\n- VMA dumps left on the console: {RC.vma(src)}.\n- {nums}\n")
        pack(d, r, note, B['date'])
json.dump(rows, open(ST / 'rows.json', 'w'), default=str)
