"""Read batch RF's store build (build-rf.json) and write the store's expected boot. 6 Dec 2026, after lane 5's proof.py.

    python3 -I proof-rf.py PKG BUILD_FOLDER STK_DIR            reads only; prints the verdict
    python3 -I proof-rf.py PKG BUILD_FOLDER STK_DIR --write    also writes RF-STORE.json beside batch_kit.py

The store is PROVED only if all of these hold:
  - the last set start's pass line says "0 left ... all done";
  - every start ran a186-gbb4 (version line 01.219.930), not the alpha;
  - both proof starts booted the same store: reused, 0 left, not the alpha's prep_5093ab9e, as many pipelines known as
    the pass stored, and completed;
  - the right env ran in each (every env line echoed in heap.log); the fit-off proof has neither fit line, the fit-on
    proof has both and reports its spares (EDEN_UP_PACK_SPARE_BLOCKS target=2 held=2).
--write refuses if RF-STORE.json is there or the RF rules are frozen.
"""
import json, pathlib, re, sys

P, B, STK = (pathlib.Path(x).expanduser() for x in sys.argv[1:4])
WRITE = '--write' in sys.argv[4:]
K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K)); sys.path.insert(0, str(STK))
import batch_kit, stk_score  # noqa: E402

VERSION = '01.219.930'
FIT = ('EDEN_UP_PACK_REFUSAL_FIT', 'EDEN_UP_PACK_SPARE_BLOCKS')
DONE = re.compile(r'Shader set prepass done: (\d+) of (\d+) keys taken .*?; (\d+) left for beside the game or the next start; '
                  r'store (\d+) records, (\d+) MiB;.*?; (all done|ended early: .*)$')
SPARES = re.compile(r'EDEN_UP_PACK_SPARE_BLOCKS target=2 held=2 ')

def folder(name):
    found = sorted(B.glob(f'run*-{name}'))
    return found[-1] if found else None

def text(d, f):
    p = d / f
    return p.read_text(errors='replace') if p.exists() else ''

def pass_line(d):
    for f in ('eden_log.txt', 'stderr.log'):
        for l in reversed(text(d, f).split('\n')):
            if m := DONE.search(l): return m
    return None

bad = []
s1, s2, off, on = (folder(n) for n in ('rf-set1', 'rf-set2', 'rf-proof-off', 'rf-proof-on'))
passes = [(x.name, pass_line(x)) for x in (s1, s2) if x]
for n, m in passes: print(f'  {n}: ' + (f'{m[1]} of {m[2]} keys, {m[3]} left, store {m[4]} records, {m[5]} MiB; {m[6]}' if m else 'no pass line'))
last = next((m for n, m in reversed(passes) if m), None)
if not last or last[3] != '0' or last[6] != 'all done': bad.append('the store is not complete (no "0 left ... all done")')

boots = {}
for label, d, fit_on in (('fit off', off, False), ('fit on', on, True)):
    if not d:
        bad.append(f'no {label} proof start'); continue
    r = stk_score.score_run(d, str(P / 'alpha-T186/PPSA98515/env.txt'))
    boot = {k: r.get(k) for k in batch_kit.STORE_BOOT}
    boots[label] = boot
    print(f'  {d.name}: {r.get("build_version_line")}, boot {boot}, {r["survival_result"]}')
    if not str(r.get('build_version_line') or '').startswith(VERSION): bad.append(f'{label}: build {r.get("build_version_line")}, not a186-gbb4')
    if boot['store_state'] != 'reused' or boot['left_to_prepare'] != 0: bad.append(f'{label}: did not reuse the store with 0 left')
    if boot['shader_store'] in (None, 'prep_5093ab9e'): bad.append(f'{label}: booted {boot["shader_store"]}, not a store of its own')
    if last and boot['pipelines_known'] != int(last[4]): bad.append(f'{label}: known {boot["pipelines_known"]} is not the pass\'s {last[4]} records')
    if r['survival_result'] != 'completed': bad.append(f'{label}: {r["survival_result"]}')
    heap, err = text(d, 'heap.log'), text(d, 'stderr.log')
    env = [l for l in text(d, 'env.txt').split('\n') if re.match('[A-Z]', l)]
    if not env or any(f'EDEN_ENV {l}' not in heap for l in env): bad.append(f'{label}: not every env line was echoed: another env ran')
    echoed = [n for n in FIT if re.search(rf'^EDEN_ENV {n}=', heap, re.M)]
    if fit_on and len(echoed) != 2: bad.append(f'fit on: the fit lines echoed were {echoed}')
    if not fit_on and echoed: bad.append(f'fit off: {echoed} echoed')
    if fit_on and not SPARES.search(err + heap): bad.append('fit on: no "EDEN_UP_PACK_SPARE_BLOCKS target=2 held=2" line')
for x in (s1, s2):
    if x and pass_line(x):
        v = stk_score.score_run(x, str(P / 'alpha-T186/PPSA98515/env.txt')).get('build_version_line')
        if not str(v or '').startswith(VERSION): bad.append(f'{x.name}: build {v}, not a186-gbb4')
if len(boots) == 2 and boots['fit off'] != boots['fit on']: bad.append(f'the two proofs booted differently: {boots}')

if bad:
    print('RF store: NOT PROVED: ' + '; '.join(bad))
else:
    out = dict(copy='rf', version=VERSION, **boots['fit off'], proof_runs=[off.name, on.name], records=int(last[4]), mib=int(last[5]))
    print('RF store: PROVED, expected boot ' + json.dumps(out))
    if WRITE:
        f = K / 'RF-STORE.json'
        if f.exists(): sys.exit(f'REFUSED: {f.name} is there')
        if (K / 'BATCH-RF-RULES.md').exists(): sys.exit('REFUSED: the RF rules are frozen already; the boot goes in before the freeze')
        f.write_text(json.dumps(out, indent=1) + '\n')
        print(f'wrote {f.name}')
sys.exit(1 if bad else 0)
