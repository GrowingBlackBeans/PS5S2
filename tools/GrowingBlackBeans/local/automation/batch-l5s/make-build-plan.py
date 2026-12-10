"""Lane 5's split (L5S, 7 Dec 2026): one title-built store per single line, as BATCH-L5-RULES.md says for a moved mix.

    python3 -I make-build-plan.py PKG KEY[,KEY...]     writes build-<KEYS>.json for the runner

Both mixes moved on 7 Dec (read-L5.txt): m against s on five of seven numbers, r on two. Each single is the control minus
ONE line, on its own store (every one of the 11 lines is in the store's name, checked below). The store control stays
l5-s (built and proved 6-7 Dec): no new build for it. Per single, three tests, exactly as automation/batch-l5's builds:
set start 1 from rs1, set start 2, proof start on the field route. Reads only; writes only this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402

# key: (mix, line). Built in pairs for the Pi's room (7 Dec): m1-m2, m3-m4, m5-m6, r1-r2, r3-r4, r5; one batch per pair.
SINGLES = {'m1': ('m', 'EDEN_STREAM_RING_MIB'), 'm2': ('m', 'EDEN_TC_SCRATCH_KEEP_MIB'), 'm3': ('m', 'EDEN_NX2_TRANSCODE_KEEP_MIB'),
           'm4': ('m', 'EDEN_GMMU_SPARSE'), 'm5': ('m', 'EDEN_PS5_LAZY_PRESENT'), 'm6': ('m', 'EDEN_VMA_BLOCK_MIB'),
           'r1': ('r', 'EDEN_NX2_RESNAPSHOT'), 'r2': ('r', 'EDEN_NX2_DOWNLOAD_GUARDS'), 'r3': ('r', 'EDEN_UP_FRITCHII_GRHAND'),
           'r4': ('r', 'EDEN_NX2_TRANSCODE_THREADS'), 'r5': ('r', 'EDEN_NX2_PIPELINE_WORKERS')}
for k, (mix, line) in SINGLES.items():
    assert line in batch_kit.L5[mix][1], f'{k}: {line} is not in L5 mix {mix}'
KEYS = sys.argv[2].split(',')
assert KEYS and all(k in SINGLES for k in KEYS) and len(set(KEYS)) == len(KEYS), f'keys: any of {list(SINGLES)}'
HERE = pathlib.Path(__file__).resolve().parent
L5 = P / 'automation/batch-l5'
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
SET = ['EDEN_UP_SHADER_SET=1', 'EDEN_UP_SHADER_SET_PREPASS=1', 'EDEN_UP_PREPASS_ALL_CORES=1', 'EDEN_UP_PREPASS_CACHE_WAIT_S=120',
       'EDEN_UP_PREPASS_BACKGROUND_AFTER_S=600', 'EDEN_UP_SHADER_SET_PREPASS_MAX_S=8400']
SEED = 'rs1'

stamp = set((K / 'translation-switches-alpha-t186.txt').read_text().split())
control = batch_kit.ctl(P, 'L5')
eboot = (P / 'alpha-T186/PPSA98515/eboot.bin').read_bytes()
for l in SET:
    n = l.split('=', 1)[0]
    assert n not in stamp and not any(c.startswith(n + '=') for c in control) and n.encode() in eboot, n
for k in KEYS:
    assert SINGLES[k][1] in stamp, f'{k}: not in the store name, so it needs no store of its own'
route = L5 / 'field-to-past-field.txt'
assert hashlib.sha1(route.read_bytes()).hexdigest()[:12] == SHA, 'the field route changed'
for f in ('field-to-past-field.txt', 'set-title.txt'):
    (HERE / f).write_bytes((L5 / f).read_bytes())


def env(k, sets):
    line = SINGLES[k][1]
    lines = [l for l in control if l.split('=', 1)[0] != line]
    assert len(lines) == len(control) - 1, f'{k}: {line} is not exactly once in the control'
    lines = [l for l in lines if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
    assert len(lines) == len(control) - 3
    return lines + (SET if sets else [])


tests = []
for k in KEYS:
    store, line = f'l5s-{k}', SINGLES[k][1]
    tests += [{'name': f'l5s-{k}-set1', 'title': TITLE, 'seconds': 9600, 'env': env(k, True), 'script': 'set-title.txt',
               'warm_copy': SEED, 'save_copy': f'{store}-1', 'note': f'L5S {k} ({line} out): set start 1, from {SEED}; the store from empty'},
              {'name': f'l5s-{k}-set2', 'title': TITLE, 'seconds': 9600, 'env': env(k, True), 'script': 'set-title.txt',
               'warm_copy': f'{store}-1', 'save_copy': store, 'note': f'L5S {k} ({line} out): set start 2, what set start 1 left'},
              {'name': f'l5s-{k}-proof', 'title': TITLE, 'seconds': 1200, 'env': env(k, False), 'script': 'field-to-past-field.txt',
               'warm_copy': store, 'fast_check': True, 'note': f'L5S {k} ({line} out): proof start on {store}'}]
out = HERE / f'build-{"-".join(KEYS)}.json'
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', ', '.join(f"{t['name']} ({t['warm_copy']}" + (f" -> {t['save_copy']})" if t.get('save_copy') else ')') for t in tests))
print(f'{len(tests)} tests, {2 * len(KEYS)} saves; about {len(KEYS) * 2.5:.1f}-{len(KEYS) * 3.6:.1f} h')
