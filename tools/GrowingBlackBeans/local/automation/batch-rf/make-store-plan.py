"""Batch RF's store build on a186-gbb4 (the alpha + waveydude's refusal fit), as one runner plan. 6 Dec 2026.

    python3 -I make-store-plan.py PKG        writes build-rf.json beside this file; reads only otherwise

a186-gbb4 computes its own translation id (0f221957..., any rebuild of the alpha here does), so the alpha's warm store
prep_5093ab9e can't load on it. This builds a store of its own with lane 5's method (automation/batch-l5/RUN.md):
  S1        set start 1   the control env plus the set lines, from the recipe seed rs1          saves rf-1
  S2        set start 2   the same env, from rf-1 (does what S1 left; nothing if S1 finished)    saves rf
  P0        proof, fit off  the control env alone, from rf, the field route (as a batch control)
  P1        proof, fit on   the control env + the fit's two lines, from rf, the field route
Neither fit line is in the store's name (checked here against the alpha's TranslationSwitches, which a186-gbb4 shares:
none of its files is a translation input), so one store serves both arms, and P1 shows the fit's lines don't change
the store. The env is the L5/RT control (byte-identical to RT's) without EDEN_TEST_BOOT and EDEN_TEST_SCRIPT, which
the runner writes itself. Every line must be in a186-gbb4's eboot.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402  the control reader

HERE = pathlib.Path(__file__).resolve().parent
L5 = P / 'automation/batch-l5'
TITLE, ROUTE_SHA = '0400486024DEC000', 'c4fada64155f'
SET = ['EDEN_UP_SHADER_SET=1', 'EDEN_UP_SHADER_SET_PREPASS=1', 'EDEN_UP_PREPASS_ALL_CORES=1', 'EDEN_UP_PREPASS_CACHE_WAIT_S=120',
       'EDEN_UP_PREPASS_BACKGROUND_AFTER_S=600', 'EDEN_UP_SHADER_SET_PREPASS_MAX_S=8400']
FIT = ['EDEN_UP_PACK_REFUSAL_FIT=1', 'EDEN_UP_PACK_SPARE_BLOCKS=2']
SEED, STORE = 'rs1', 'rf'

eboot = (P / 'a186-gbb4/PPSA98515/eboot.bin').read_bytes()
assert b'01.219.930' in (P / 'a186-gbb4/PPSA98515/sce_sys/param.json').read_bytes(), 'a186-gbb4 is not 01.219.930'
stamp = set((K / 'translation-switches-alpha-t186.txt').read_text().split())
control = batch_kit.ctl(P, 'L5')
assert control == batch_kit.ctl(P, 'RT'), 'the L5 control is no longer RT\'s'
for l in SET + FIT:
    n = l.split('=', 1)[0]
    assert n not in stamp, f'{n} is in the store name'
    assert not any(c.startswith(n + '=') for c in control), f'{n} is already in the control'
    assert n.encode() in eboot, f'{n} is not in a186-gbb4\'s eboot'
for c in control:
    assert c.split('=', 1)[0].encode() in eboot, f'control line {c} is not in a186-gbb4\'s eboot'
assert 'EDEN_GUEST_SWAP=3' in control and 'EDEN_UP_PACK_ON_REFUSAL=1' in control, 'the fit acts on pack-on-refusal with swap 3'

route = L5 / 'field-to-past-field.txt'
assert hashlib.sha1(route.read_bytes()).hexdigest()[:12] == ROUTE_SHA, 'the field route changed'
(HERE / 'field-to-past-field.txt').write_bytes(route.read_bytes())
(HERE / 'set-title.txt').write_bytes((L5 / 'set-title.txt').read_bytes())

base = [l for l in control if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
assert len(base) == len(control) - 2
tests = [
    {'name': 'rf-set1', 'title': TITLE, 'seconds': 9600, 'env': base + SET, 'script': 'set-title.txt',
     'warm_copy': SEED, 'save_copy': f'{STORE}-1',
     'note': f'RF store: set start 1 on a186-gbb4, from the recipe seed {SEED}; the store from empty'},
    {'name': 'rf-set2', 'title': TITLE, 'seconds': 9600, 'env': base + SET, 'script': 'set-title.txt',
     'warm_copy': f'{STORE}-1', 'save_copy': STORE,
     'note': 'RF store: set start 2, what set start 1 left (nothing if it finished)'},
    {'name': 'rf-proof-off', 'title': TITLE, 'seconds': 1200, 'env': base, 'script': 'field-to-past-field.txt',
     'warm_copy': STORE, 'fast_check': True,
     'note': f'RF store: proof start, fit off, on {STORE}; its boot is the expected boot (proof-rf.py)'},
    {'name': 'rf-proof-on', 'title': TITLE, 'seconds': 1200, 'env': base + FIT, 'script': 'field-to-past-field.txt',
     'warm_copy': STORE, 'fast_check': True,
     'note': f'RF store: proof start, fit and 2 spares on, on {STORE}; must boot the same store'},
]
out = HERE / 'build-rf.json'
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', ', '.join(f"{t['name']} ({t['warm_copy']}" + (f" -> {t['save_copy']})" if t.get('save_copy') else ')') for t in tests))
print('about 2.7-3.9 h: a set start 2.2-2.6 h, S2 minutes if S1 finished, each proof start ~12 min')
