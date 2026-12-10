"""9c step 1, D0: eight docked controls as a runner plan (sessions/2026-12-07/findings/9C-DESIGN.md), 7 Dec 2026.

    python3 -I make-d0-plan.py PKG      writes d0-01-08.json and field-to-past-field.txt here

Each test is L5's control exactly (the control env without EDEN_TEST_BOOT and EDEN_TEST_SCRIPT, which the runner writes),
the warm field route, ws2 restored before every start (--warm-copy). Docked is the app's menu, set by hand before the
plan; nothing in the env says docked. Reads only; writes only this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4'))
import batch_kit  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
route = P / 'automation/batch-l5/field-to-past-field.txt'
assert hashlib.sha1(route.read_bytes()).hexdigest()[:12] == SHA, 'the field route changed'
(HERE / 'field-to-past-field.txt').write_bytes(route.read_bytes())
C = batch_kit.ctl(P, 'L5')
assert sum(l == f'EDEN_TEST_BOOT={TITLE}' for l in C) == 1 and sum(l.startswith('EDEN_TEST_SCRIPT=') for l in C) == 1
env = [l for l in C if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
l5c = json.loads((P / 'automation/batch-l5/l5-01-32.json').read_text())[0]
assert l5c['name'].endswith('-C1') and l5c['env'] == env, 'not the same env as L5\'s controls'
tests = [{'name': f'd0-docked-C{i}', 'title': TITLE, 'seconds': 1200, 'env': env, 'script': 'field-to-past-field.txt', 'fast_check': True}
         for i in range(1, 9)]
(HERE / 'd0-01-08.json').write_text(json.dumps(tests, indent=1) + '\n')
print(f'd0-01-08.json: 8 docked controls, {len(env)} env lines (= L5\'s controls), route {SHA}; about 2.2 h')
