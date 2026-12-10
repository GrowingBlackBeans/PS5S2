"""The waits probe as a batch folder: the control env plus EDEN_UP_FAULT_LOG=1, nothing else.

    python3 -I make-probe.py PKG OUT          writes OUT/runM1C-29-PROBE (env.txt, script.txt, declared.json)

Log only on this control: GPU_READ_THROUGH=2 and FAULT_RESERVE=1 already turn the fault path on
(guest_memory_service.inc:2992, GpuReadSwitchesOn), so the switch adds only the capped EDEN_UP_FAULT_WAIT lines.
Not in the shader store's stamp. Not read with batch C: counted by waits.py for the batch D decision.
"""
import hashlib, json, pathlib, shutil, sys
P, O = (pathlib.Path(a).expanduser() for a in sys.argv[1:3])
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4'))
import batch_kit  # noqa: E402
r = 'runM1C-29-PROBE'; d = O / r
assert not d.exists(), f'{d} exists: nothing written'
rf, rsha = batch_kit.rules('C')
body = batch_kit.control(P)
i = next(k for k, l in enumerate(body) if l.startswith('EDEN_UP_FAULT_LAST_TRY='))
body = body[:i + 1] + ['EDEN_UP_FAULT_LOG=1'] + body[i + 1:]
d.mkdir(parents=True)
src = P / 'sessions/2026-11-22/runs/runRC-1-C1/script.txt'
shutil.copy(src, d / 'script.txt')
assert hashlib.sha1((d / 'script.txt').read_bytes()).hexdigest()[:12] == batch_kit.SHA
head = [f'# {r} - batch C, start 29 of 29: THE WAITS PROBE, not a control and not an arm. The control env plus EDEN_UP_FAULT_LOG=1.',
        '# For the alpha T186 (01.219.028) as installed. DO NOT accept an update the launcher offers.',
        '# Log only here (the fault path is already on). Counted for the batch D decision, not read with batch C.',
        f'# Rules: {rf.name}, sha1 {rsha}, frozen before start 1.']
(d / 'env.txt').write_text('\n'.join(head + body) + '\n')
j = dict(run_id=r, control=False, intended_cache='warm', route=batch_kit.SCRIPT, route_sha1_12=batch_kit.SHA,
         build=dict(tag='alpha-T186', note='the release eboot as installed, 01.219.028'), firmware='13.60',
         console='base PS5, handheld, 1x', env_from='env-control/env.txt: the script line changed and EDEN_UP_FAULT_LOG=1 added',
         intent='Phase 4 waits probe: which waits happen on the field route, for the batch D decision.',
         batch='M1 batch C', batch_position=29, rules_sha1_12=rsha, probe=dict(line_added='EDEN_UP_FAULT_LOG=1'))
(d / 'declared.json').write_text(json.dumps(j, indent=2) + '\n')
print(r, 'written:', len(body), 'settings lines')
