"""The morning after a runner batch: RUN.md's desk steps 1-2 in one command, stopping at the first problem (1 Dec 2026).

    python3 -I automation/batch-l5/after.py PKG RESULT STK                 the whole thing, for L5
    python3 -I automation/batch-l5/after.py PKG RESULT STK --check-only    step 1 only; writes nothing
    python3 -I automation/batch-l5/after.py PKG RESULT STK --notes-read    go on past runner notes you have read
    ... --read-anyway    read after you've decided about starts that don't count (the read leaves them out)

    --batch L4B --runs PKG/sessions/2026-11-30/runs   another batch, or folders already filed (how this was tested)

RESULT is the runner's auto-... folder, copied into automation/batch-l5/. In order:
 1. the copy: every start of the plan is there (or the batch stopped, and the summary says why), no 0-byte file,
    a restore recorded for every start, the app's menu file the same as L4's, no FAST start (state-check's rule);
    every runner note is printed, and the script stops there until --notes-read says you've read them (memory
    "runner notes are stops": a note can mean the start ran another env);
 2. the import (the batch's own import-run.py, all-or-nothing), unless every folder already has its logs;
 3. batch_kit.py start for each start: anything not warm, not as written, or not completed stops it;
 4. batch_kit.py read, saved beside the result as read-<batch>.txt.
The read prints the call.
"""
import argparse, importlib.util, json, pathlib, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('pkg'); ap.add_argument('result'); ap.add_argument('stk')
ap.add_argument('--batch', default='L5'); ap.add_argument('--runs')
ap.add_argument('--check-only', action='store_true'); ap.add_argument('--read-anyway', action='store_true'); ap.add_argument('--notes-read', action='store_true')
A = ap.parse_args()
P = pathlib.Path(A.pkg).expanduser(); R = pathlib.Path(A.result).expanduser(); B = A.batch
O = pathlib.Path(A.runs).expanduser() if A.runs else P
KIT = P / 'sessions/2026-11-22/findings/phase4/batch_kit.py'
L4_CONFIG = P / 'automation/batch-l4/auto-20261129-200720-l4-01-40/config-before.json'
# 8 Dec (9C): a docked batch's menu is D0's (the same as L4's but console_mode docked)
MENU = {'9C': P / 'automation/batch-9c/auto-20261208-101452-d0-01-08/config-before.json'}
MENU['9CF'] = MENU['9C']   # 8 Dec: 9C's split, docked as 9C
sys.path.insert(0, str(KIT.parent)); import batch_kit as K  # noqa: E402
_s = importlib.util.spec_from_file_location('state_check', P / 'automation/state-check.py')
SC = importlib.util.module_from_spec(_s); _s.loader.exec_module(SC)


def stop(msg): print(f'STOP: {msg}'); sys.exit(1)
def kit(*a): return subprocess.run([sys.executable, '-I', str(KIT), *a], capture_output=True, text=True)


# 1. the copy
plan = K.plan(B); want = [r for _, _, _, r in plan]; ARM = {r: x for _, x, _, r in plan}
got = {d.name.split('-', 1)[1]: d for d in R.iterdir() if d.is_dir() and re.match(rf'run\d+-runM1{B}-\d\d-', d.name)}
summary = (R / 'summary.md').read_text() if (R / 'summary.md').exists() else stop('no summary.md: was the copy finished?')
missing = [r for r in want if r not in got]
print(f'{B}: {len(got)} of {len(want)} starts in the result')
if missing:
    print(f'  missing: {missing[0]} .. {missing[-1]} ({len(missing)})')
    if f'All {len(want)} test(s) ran' in summary: stop('the summary says all ran, but folders are missing: copy it again')
    why = [l for l in summary.split('\n') if re.search(r'stop|hang|refus|fast|env_not', l, re.I)]
    print('  the summary on why it stopped:'); [print('   ', l) for l in why[:8]]
zero = [f for f in R.rglob('*') if f.is_file() and f.stat().st_size == 0
        and f.name not in ('test-quit', 'test-boot-once')]
if zero: stop(f'{len(zero)} empty files, e.g. {zero[0].relative_to(R)}: the stick copy (25 Nov) did it once; copy again')
notes = []
for name, d in sorted(got.items()):
    res = json.loads((d / 'result.json').read_text()) if (d / 'result.json').exists() else stop(f'{name}: no result.json')
    if not (res.get('warm_restore') or {}).get('ok'): stop(f'{name}: no whole-cache restore recorded: it does not count')
    # L5: each start restored ITS copy (controls ws2, an arm its own store, BATCH-L5-RULES.md)
    own = K.STORE_ARM.get((B, ARM[name]), 'ws2')
    if res['warm_restore'].get('copy') != own: stop(f"{name}: restored {res['warm_restore'].get('copy')}, not {own}: it does not count")
    if res.get('ending') != 'script_end': notes.append(f"{name}: ended {res.get('ending')} {res.get('detail', '')}")
    notes += [f'{name}: {n}' for n in res.get('notes') or []]
    _script, ring, fps, _gate, state = SC.check(str(d))
    if state == 'FAST': stop(f'{name}: FAST state ({ring:.0f}k ring words, {fps:.1f} fps)')
print(f'  all {len(got)} restored (each from its own copy), none FAST, no empty file')
cb = R / 'config-before.json'
if not cb.exists(): stop('no config-before.json')
REF = MENU.get(B, L4_CONFIG); WHO = 'D0\'s (docked)' if B in MENU else 'L4\'s'
a, b = json.loads(cb.read_text()), json.loads(REF.read_text())
# 7 Dec: the recent-games list is not a setting (another game opened on the console added to it); note it, don't stop
ra, rb = (x.get('library', {}).pop('recent', None) for x in (a, b))
if ra != rb: print(f"  note: the app's recent-games list differs from {WHO} ({ra}); not a setting, not checked")
diff = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
if diff: stop(f"the app's menu file differs from {WHO} in {diff}: a menu change from play may have reached the batch")
print(f"  the app's menu file is the same as {WHO}")
if notes:
    print(f'  {len(notes)} runner notes; read every one before a start is counted:'); [print('   ', n) for n in notes]
    if not A.notes_read: stop('runner notes above; rerun with --notes-read once you have read them')
if A.check_only: print('check only: nothing written'); sys.exit(0)

# 2. the import
names = [r for r in want if r in got]
if all((O / r / 'stderr.log').exists() for r in names): print('import: already done')
else:
    imp = P / ('automation/batch-l5s/import-run.py' if B.startswith('L5S') else f'automation/batch-{B.lower()}/import-run.py')   # 7 Dec: L5S sittings
    out = subprocess.run([sys.executable, '-I', str(imp), str(P), str(R)], capture_output=True, text=True)
    print(out.stdout[-1500:])
    if out.returncode: stop(f'the import refused (nothing written):\n{out.stderr[-1500:]}')

# 2b. the base check (10 Dec, MEASURING.md 1a): every start on the alpha + the control env + its own lines.
# A batch that needs more (a named test build, lines on both sides) lists them in automation/batch-<b>/BASE-ALLOW.txt:
# "build <version line>" or "line <NAME>", one a line, copied from its frozen rules.
_allow = P / 'automation' / f'batch-{B.lower()}' / 'BASE-ALLOW.txt'
_extra = []
if _allow.is_file():
    for _l in _allow.read_text().splitlines():
        _k, _, _v = _l.strip().partition(' ')
        if _k == 'build': _extra += ['--allow-build', _v.strip()]
        elif _k == 'line': _extra += ['--arm', _v.strip()]
    print(f'base check: allowances from {_allow.name}: {_extra}')
_runs = [str(O / r) for r in [r for r in want if r in got] if (O / r).is_dir()]
out = subprocess.run([sys.executable, '-I', str(pathlib.Path(A.stk) / 'base_check.py'), *_runs,
                      '--alpha-env', str(P / 'alpha-T186/PPSA98515/env.txt'), *_extra], capture_output=True, text=True)
print('\n'.join(l for l in out.stdout.splitlines() if 'OFF BASE' in l or l.startswith('    ') or ' on the control' in l))
if out.returncode == 2: stop(f'the base check could not run:\n{out.stderr[-800:]}')
if out.returncode: stop('starts above are OFF BASE (MEASURING.md 1a): find out why before anything is read')

# 3. each start
bad = []
for i, a, _, r in plan:
    if r not in got: continue
    out = kit('start', str(P), B, str(O), str(i), A.stk); text = out.stdout + out.stderr
    print(text.rstrip())
    if out.returncode or 'NOT warm' in text or 'WRONG SETTINGS' in text or not re.search(r'^\s+completed', text, re.M):
        bad.append(r)
if bad and not A.read_anyway:
    stop(f'{len(bad)} starts do not count as they stand: {bad}. Decide each (rules: reruns, or the hold), then --read-anyway')
if bad: print(f'reading anyway; {len(bad)} starts that do not count: {bad} (the read leaves them out)')

# 4. the read
out = kit('read', str(P), B, str(O), A.stk); text = out.stdout + out.stderr
(R.parent / f'read-{B}.txt').write_text(text); print(text)
if out.returncode: stop('the read failed')
print(f'saved {R.parent / f"read-{B}.txt"}. Next: the read doc, from read-{B}.txt')
