"""Read L5S's store builds and proof starts; write each proved single's expected boot (BATCH-L5S-RULES.md, "The stores").

    python3 -I proof.py PKG BUILD_FOLDER STK_DIR            reads only; prints each single's verdict
    python3 -I proof.py PKG BUILD_FOLDER STK_DIR --write    also adds the proved singles to L5S-STORES.json

BUILD_FOLDER: the runner's folder for build-<a>-<b>.json, copied back from the Pi. As automation/batch-l5/proof.py, for
each single in it (l5s-<key>-set1/-set2/-proof): the store COMPLETE ("0 left ... all done"); the proof start booted it
reused, 0 left, a store id of its own (not ws2's prep_5093ab9e), as many known as the pass stored, completed; every env
line echoed and the single's line absent. --write adds singles not yet in L5S-STORES.json and changes none; it refuses
for a single whose sitting's folders are made (its boot must be in before them).
"""
import json, pathlib, re, sys

P, B, STK = (pathlib.Path(x).expanduser() for x in sys.argv[1:4])
WRITE = '--write' in sys.argv[4:]
K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K)); sys.path.insert(0, str(STK))
import batch_kit, stk_score  # noqa: E402

DONE = re.compile(r'Shader set prepass done: (\d+) of (\d+) keys taken .*?; (\d+) left for beside the game or the next start; '
                  r'store (\d+) records, (\d+) MiB;.*?; (all done|ended early: .*)$')


def folder(name):
    found = sorted(B.glob(f'run*-{name}'))
    return found[-1] if found else None


def pass_line(d):
    for f in ('eden_log.txt', 'stderr.log'):
        p = d / f
        if p.exists():
            for l in reversed(p.read_text(errors='replace').split('\n')):
                if m := DONE.search(l): return m
    return None


out, bad_any, seen = {}, False, []
for k, line in batch_kit.L5S_LINES.items():
    s1, s2, pr = folder(f'l5s-{k}-set1'), folder(f'l5s-{k}-set2'), folder(f'l5s-{k}-proof')
    if not (s1 or s2 or pr): continue
    seen.append(k); bad = []
    passes = [(x.name, pass_line(x)) for x in (s1, s2) if x]
    for n, m in passes: print(f'  {n}: ' + (f'{m[1]} of {m[2]} keys, {m[3]} left, store {m[4]} records, {m[5]} MiB; {m[6]}' if m else 'no pass line'))
    last = next((m for n, m in reversed(passes) if m), None)
    if not last or last[3] != '0' or last[6] != 'all done': bad.append('the store is not complete (no "0 left ... all done")')
    if not pr: bad.append('no proof start')
    else:
        r = stk_score.score_run(pr, str(P / 'alpha-T186/PPSA98515/env.txt'))
        boot = {x: r.get(x) for x in batch_kit.STORE_BOOT}
        print(f'  {pr.name}: boot {boot}, {r["survival_result"]}')
        if boot['store_state'] != 'reused' or boot['left_to_prepare'] != 0: bad.append('the proof start did not reuse the store with 0 left')
        if boot['shader_store'] in (None, 'prep_5093ab9e'): bad.append(f'the proof start booted {boot["shader_store"]}, not a store of its own')
        if last and boot['pipelines_known'] != int(last[4]): bad.append(f'known {boot["pipelines_known"]} is not the pass\'s {last[4]} records')
        if r['survival_result'] != 'completed': bad.append(f'the proof start {r["survival_result"]}')
        heap = (pr / 'heap.log').read_text(errors='replace') if (pr / 'heap.log').exists() else ''
        env = [l for l in (pr / 'env.txt').read_text().split('\n') if re.match('[A-Z]', l)] if (pr / 'env.txt').exists() else []
        if not env or any(f'EDEN_ENV {l}' not in heap for l in env): bad.append('not every env line was echoed: another env ran')
        if re.search(rf'^EDEN_ENV {line}=', heap, re.M): bad.append('its line was echoed: the single did not take')
        want = [l for l in batch_kit.ctl(P, 'L5') if l.split('=', 1)[0] != line and not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
        ran = [l for l in env if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
        if ran != want: bad.append(f'its env is not the control minus {line} ({len(ran)} lines, {len(want)} wanted)')
        if not bad: out[k] = dict(copy=f'l5s-{k}', line=line, **boot, proof_run=pr.name, records=int(last[4]), mib=int(last[5]))
    print(f'{k} ({line} out): ' + ('PROVED, expected boot ' + json.dumps(out[k]) if not bad else 'NOT PROVED: ' + '; '.join(bad)))
    bad_any |= bool(bad)
if not seen: sys.exit(f'no l5s-<key>-... folder in {B}')

if WRITE:
    f = K / 'L5S-STORES.json'
    old = json.loads(f.read_text()) if f.exists() else {}
    new = {k: v for k, v in out.items() if k not in old}
    for k in new:
        b = next(b for b, ks in batch_kit.L5S_SITTINGS.items() if k in ks)
        if any((P / r).exists() for *_, r in batch_kit.plan(b)): sys.exit(f'REFUSED: {b}\'s folders are made already; {k}\'s boot goes in before them')
    if not new: sys.exit('REFUSED: no single proved that is not in L5S-STORES.json already')
    f.write_text(json.dumps({**old, **new}, indent=1) + '\n')
    print(f'wrote {f.name}: {", ".join(new)}' + (f' (beside {", ".join(old)})' if old else '') + ('; some NOT proved: see the rules, "The stores"' if bad_any else ''))
