"""Lane 5's store builds as one runner plan (BATCH-L5-RULES.md, "The stores"), 5 Dec 2026.

    python3 -I make-build-plan.py PKG [ARMS]       ARMS: any of m p r s, in order (default: m p r); writes build-<ARMS>.json

s is the store control (6 Dec, after the fresh-eyes review): the control env itself, its store built at the title the
same way as the arms' (rs1, set starts), so the batch can tell an arm's lines from how its store was built. Its store
has ws2's name; it is told apart by its copy (l5-s) and its counts.

Per arm, three tests (runner-31ace18 with warm_copy and save_copy, 3 and 5 Dec):
  S1  set start 1   the arm's env plus the set lines, from the recipe seed rs1         saves l5-<arm>-1
  S2  set start 2   the same env, from l5-<arm>-1 (does what S1 left; nothing if done)  saves l5-<arm>
  P   proof start   the arm's env alone, from l5-<arm>, the field route (as a batch start)
A set start runs its pass before the game (cut at 8,400 s); its script (set-title.txt) ends it 30 s after the game
starts, at the title, so it never plays. The arm's env is the L5 batch folders' env: the control (byte-identical to
RT's) minus the arm's lines, without EDEN_TEST_BOOT and EDEN_TEST_SCRIPT, which the runner writes itself. None of the
set lines is in the store's name (checked here against the alpha's TranslationSwitches), so the store a set start
builds is the one the arm's starts boot. Reads only; writes only this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402  the L5 arms and the control reader

STORE_CONTROL = ('store control', [])   # s: no line out; the control env on a title-built store
ARMS = list(sys.argv[2]) if len(sys.argv) > 2 else ['m', 'p', 'r']
assert ARMS and all(a in batch_kit.L5 or a == 's' for a in ARMS) and len(set(ARMS)) == len(ARMS), f'arms: any of {list(batch_kit.L5)}'
HERE = pathlib.Path(__file__).resolve().parent
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
SET = ['EDEN_UP_SHADER_SET=1', 'EDEN_UP_SHADER_SET_PREPASS=1', 'EDEN_UP_PREPASS_ALL_CORES=1', 'EDEN_UP_PREPASS_CACHE_WAIT_S=120',
       'EDEN_UP_PREPASS_BACKGROUND_AFTER_S=600', 'EDEN_UP_SHADER_SET_PREPASS_MAX_S=8400']
SEED = 'rs1'

stamp = set((K / 'translation-switches-alpha-t186.txt').read_text().split())
control = batch_kit.ctl(P, 'L5')
for l in SET:
    n = l.split('=', 1)[0]
    assert n not in stamp, f'{n} is in the store name: the set start would build another store'
    assert not any(c.startswith(n + '=') for c in control), f'{n} is already in the control'
    assert n.encode() in (P / 'alpha-T186/PPSA98515/eboot.bin').read_bytes(), f'{n} is not in the installed eboot'

route = P / 'automation/batch-rt/field-to-past-field.txt'
assert hashlib.sha1(route.read_bytes()).hexdigest()[:12] == SHA, 'the field route changed'
(HERE / 'field-to-past-field.txt').write_bytes(route.read_bytes())
(HERE / 'set-title.txt').write_text(
    '# Lane 5 set start (5 Dec 2026): the shader set pass runs before the game; this script only ends the start.\n'
    '# Its clock counts from the game\'s start (EDEN_GUEST_START), which comes after the pass. No input: the game\n'
    '# stays at the title, and the runner ends the start 10 s after END (auto-run-wait.py --tail).\n'
    '30 END\n')

def env(a, sets):
    name, rm = STORE_CONTROL if a == 's' else batch_kit.L5[a]
    lines = [l for l in control if l.split('=', 1)[0] not in rm]
    assert lines.count(f'EDEN_TEST_BOOT={TITLE}') == 1 and sum(l.startswith('EDEN_TEST_SCRIPT=') for l in lines) == 1
    lines = [l for l in lines if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
    assert len(lines) == len(control) - len(rm) - 2 and (a == 's' or set(rm) & stamp)
    return lines + (SET if sets else [])

tests = []
for a in ARMS:
    store = 'l5-s' if a == 's' else batch_kit.STORE_ARM[('L5', a)]
    label = (STORE_CONTROL if a == 's' else batch_kit.L5[a])[0]
    tests += [{'name': f'l5-{a}-set1', 'title': TITLE, 'seconds': 9600, 'env': env(a, True), 'script': 'set-title.txt',
               'warm_copy': SEED, 'save_copy': f'{store}-1',
               'note': f'L5 {label}: set start 1, from the recipe seed {SEED}; the store from empty'},
              {'name': f'l5-{a}-set2', 'title': TITLE, 'seconds': 9600, 'env': env(a, True), 'script': 'set-title.txt',
               'warm_copy': f'{store}-1', 'save_copy': store,
               'note': f'L5 {label}: set start 2, what set start 1 left (nothing if it finished)'},
              {'name': f'l5-{a}-proof', 'title': TITLE, 'seconds': 1200, 'env': env(a, False), 'script': 'field-to-past-field.txt',
               'warm_copy': store, 'fast_check': True,
               'note': f'L5 {label}: proof start on {store}; its boot is the arm\'s expected boot (proof.py)'}]
out = HERE / f'build-{"".join(ARMS)}.json'
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', ', '.join(f"{t['name']} ({t['warm_copy']}" + (f" -> {t['save_copy']})" if t.get('save_copy') else ')') for t in tests))
print(f'about {len(ARMS) * 2.5:.1f}-{len(ARMS) * 3.6:.1f} h: a set start 2.2-2.6 h (ws2 took 2:12 in one), S2 minutes if S1 finished, the proof start ~12 min')
