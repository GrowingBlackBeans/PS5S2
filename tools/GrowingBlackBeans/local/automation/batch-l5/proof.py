"""Read lane 5's store builds and proof starts, and write each proved arm's expected boot (BATCH-L5-RULES.md, "The stores").

    python3 -I proof.py PKG BUILD_FOLDER STK_DIR            reads only; prints each arm's verdict
    python3 -I proof.py PKG BUILD_FOLDER STK_DIR --write    also writes L5-STORES.json beside batch_kit.py
    ... --also OTHER_BUILD_FOLDER                           read arms from a second build folder too (6 Dec)
    ... --add                                               with --write: add arms not yet in L5-STORES.json, change none

BUILD_FOLDER: the runner's folder for build-<arms>.json (auto-...-build-...), copied back from the Pi. For each arm in it:
  - the store is COMPLETE: the last set start's pass line says "0 left ... all done" (S2's, or S1's if S2 had nothing);
  - the proof start booted that store: reused, 0 left to prepare, a store id other than ws2's prep_5093ab9e, as many
    pipelines known as the pass stored records, and the run completed; for the store control s (amendment 2, 6 Dec),
    which has no line out, ws2's store id itself, but not ws2's own records and count (3, 4): the title-built store;
  - the right env ran (every env line echoed in heap.log; the arm's own lines absent).
Then its boot (store id, state, known, left, own records, Total Pipeline Count) is the arm's expected boot. --write
refuses if L5-STORES.json is there (an arm proved later is added by hand, with an amendment) or if the frozen rules
already exist (the boots must be in before the freeze).
"""
import json, pathlib, re, sys

P, B, STK = (pathlib.Path(x).expanduser() for x in sys.argv[1:4])
WRITE = '--write' in sys.argv[4:]; ADD = '--add' in sys.argv[4:]
# 6 Dec: lane 5's arms were built on two nights (build-mp for m, build-r for r). --also FOLDER adds another build
# folder, so one --write records every proved arm (a second --write is refused by design).
ALSO = [pathlib.Path(sys.argv[i + 1]).expanduser() for i, a in enumerate(sys.argv) if a == '--also']
K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K)); sys.path.insert(0, str(STK))
import batch_kit, stk_score  # noqa: E402

DONE = re.compile(r'Shader set prepass done: (\d+) of (\d+) keys taken .*?; (\d+) left for beside the game or the next start; '
                  r'store (\d+) records, (\d+) MiB;.*?; (all done|ended early: .*)$')

def folder(name):
    found = [f for b in [B] + ALSO for f in sorted(b.glob(f'run*-{name}'))]
    return found[-1] if found else None

def pass_line(d):
    for f in ('eden_log.txt', 'stderr.log'):
        p = d / f
        if p.exists():
            for l in reversed(p.read_text(errors='replace').split('\n')):
                if m := DONE.search(l): return m
    return None

out, bad_any = {}, False
for a, (name, rm) in batch_kit.L5.items():
    s1, s2, pr = folder(f'l5-{a}-set1'), folder(f'l5-{a}-set2'), folder(f'l5-{a}-proof')
    if not (s1 or s2 or pr): continue
    bad = []
    passes = [(x.name, pass_line(x)) for x in (s1, s2) if x]
    for n, m in passes: print(f'  {n}: ' + (f'{m[1]} of {m[2]} keys, {m[3]} left, store {m[4]} records, {m[5]} MiB; {m[6]}' if m else 'no pass line'))
    last = next((m for n, m in reversed(passes) if m), None)
    if not last or last[3] != '0' or last[6] != 'all done': bad.append('the store is not complete (no "0 left ... all done")')
    if not pr: bad.append('no proof start')
    else:
        r = stk_score.score_run(pr, str(P / 'alpha-T186/PPSA98515/env.txt'))
        boot = {k: r.get(k) for k in batch_kit.STORE_BOOT}
        print(f'  {pr.name}: boot {boot}, {r["survival_result"]}')
        if boot['store_state'] != 'reused' or boot['left_to_prepare'] != 0: bad.append('the proof start did not reuse the store with 0 left')
        if ('L5', a) in batch_kit.STORE_CONTROL:   # no line out: ws2's name, built at the title
            if boot['shader_store'] != 'prep_5093ab9e': bad.append(f'the store control booted {boot["shader_store"]}, not ws2\'s name')
            if (boot['own_records'], boot['total_pipeline_count']) == (3, 4): bad.append('own records 3, count 4: that is ws2\'s store, not the title-built one')
        elif boot['shader_store'] in (None, 'prep_5093ab9e'): bad.append(f'the proof start booted {boot["shader_store"]}, not a store of its own')
        if last and boot['pipelines_known'] != int(last[4]): bad.append(f'known {boot["pipelines_known"]} is not the pass\'s {last[4]} records')
        if r['survival_result'] != 'completed': bad.append(f'the proof start {r["survival_result"]}')
        heap = (pr / 'heap.log').read_text(errors='replace') if (pr / 'heap.log').exists() else ''
        env = [l for l in (pr / 'env.txt').read_text().split('\n') if re.match('[A-Z]', l)] if (pr / 'env.txt').exists() else []
        if not env or any(f'EDEN_ENV {l}' not in heap for l in env): bad.append('not every env line was echoed: another env ran')
        if any(re.search(rf'^EDEN_ENV {n}=', heap, re.M) for n in rm): bad.append('an arm line was echoed: the arm did not take')
        if not bad: out[a] = dict(copy=batch_kit.STORE_ARM[('L5', a)], **boot, proof_run=pr.name, records=int(last[4]), mib=int(last[5]))
    print(f'{name} ({a}): ' + ('PROVED, expected boot ' + json.dumps(out[a]) if not bad else 'NOT PROVED: ' + '; '.join(bad)))
    bad_any |= bool(bad)

if WRITE:
    f = K / 'L5-STORES.json'
    old = json.loads(f.read_text()) if f.exists() else {}
    if old and not ADD: sys.exit(f'REFUSED: {f.name} is there; --add adds arms it lacks, with an amendment')
    if ADD: out = {a: v for a, v in out.items() if a not in old}
    if (K / 'BATCH-L5-RULES.md').exists(): sys.exit('REFUSED: the rules are frozen already; the boots go in before the freeze')
    if not out: sys.exit('REFUSED: no arm proved')
    f.write_text(json.dumps({**old, **out}, indent=1) + '\n')
    print(f'wrote {f.name}: {", ".join(out)}' + (f' added to {", ".join(old)}' if old else '') + ('; NOT proved: amend the draft rules before freezing' if bad_any else ''))
