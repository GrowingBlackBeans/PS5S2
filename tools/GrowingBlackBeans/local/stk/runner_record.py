"""STK runner_record.py (adopted 4 Dec 2026 from the cycle-1 evaluation; written by Fable B). A small reader for the runner's own record of a start (result.json or runner-result.json in the run folder).
A reader only: the scorer doesn't use it yet (review of #66). When it's wired in, `trusted()` decides: a clear record
(completed, crashed, froze, route miss, void) outranks the scorer's survival, because the scorer can't see a runner
refusal; an unreadable or odd record ("other") falls back to the scorer instead of winning.

    outcome(run_folder) -> None when there is no record, else dict(ending, kind, detail, seconds, thread)
kind: completed (script_end) | crashed (crash) | froze (freeze) | route_miss (script_stopped: a WAIT or STEER timed out)
      | void (env_not_taken: the app did not start with this folder's env) | other
python3 -I runner.py --test"""
import json, pathlib, re, sys
KIND = {'script_end': 'completed', 'crash': 'crashed', 'freeze': 'froze', 'script_stopped': 'route_miss', 'env_not_taken': 'void'}
THREAD = re.compile(r' on (\w+) at ')
LINE = re.compile(r'(wait_timeout|steer_timeout) line=(\d+)')


def outcome(folder):
    bad = None
    for n in ('runner-result.json', 'result.json'):
        f = pathlib.Path(folder) / n
        if f.exists():
            # review of #66: an unreadable runner-result.json falls through to result.json before giving up
            try: j = json.loads(f.read_text(errors='replace'))
            except ValueError:
                bad = dict(ending='unreadable', kind='other', detail=n, seconds=None, thread=None, miss=None); continue
            if not isinstance(j, dict):
                bad = dict(ending='unreadable', kind='other', detail=n, seconds=None, thread=None, miss=None); continue
            e = str(j.get('ending')); d = str(j.get('detail') or '')
            t = THREAD.search(d); m = LINE.search(d)
            return dict(ending=e, kind=KIND.get(e, 'other'), detail=d[:160], seconds=j.get('seconds'),
                        thread=t.group(1) if t and e == 'crash' else None, miss=f'{m.group(1)} line {m.group(2)}' if m else None)
    return bad


def trusted(o):
    """True when a runner record should outrank the scorer's survival: present, readable, and of a known kind."""
    return o is not None and o.get('kind') in ('completed', 'crashed', 'froze', 'route_miss', 'void')


def test():
    import tempfile
    d = pathlib.Path(tempfile.mkdtemp())
    assert outcome(d) is None
    (d / 'result.json').write_text(json.dumps(dict(ending='crash', detail='SIGSEGV (invalid memory access), code 2, address 0x1 on GPUBack at 0x8 (outside)', seconds=385)))
    o = outcome(d); assert o['kind'] == 'crashed' and o['thread'] == 'GPUBack' and o['seconds'] == 385, o
    (d / 'result.json').write_text(json.dumps(dict(ending='script_stopped', detail='EDEN_TEST wait_timeout line=92 at=184.0 best=100', seconds=233)))
    o = outcome(d); assert o['kind'] == 'route_miss' and o['miss'] == 'wait_timeout line 92' and o['thread'] is None, o
    (d / 'result.json').write_text(json.dumps(dict(ending='freeze', detail='A guest thread has waited 30 s for the GPU thread', seconds=374)))
    assert outcome(d)['kind'] == 'froze'
    (d / 'result.json').write_text(json.dumps(dict(ending='env_not_taken'))); assert outcome(d)['kind'] == 'void'
    (d / 'result.json').write_text(json.dumps(dict(ending='script_end'))); assert outcome(d)['kind'] == 'completed'
    (d / 'runner-result.json').write_text(json.dumps(dict(ending='crash', detail='x'))); assert outcome(d)['kind'] == 'crashed'   # runner-result.json first
    (d / 'runner-result.json').write_text('{broken'); assert outcome(d)['kind'] == 'completed'   # broken: falls back to result.json
    (d / 'result.json').write_text('[1, 2]'); assert outcome(d)['kind'] == 'other'                 # both unusable: other
    (d / 'result.json').unlink(); assert outcome(d)['kind'] == 'other' and outcome(d)['detail'] == 'runner-result.json'
    assert trusted(dict(kind='crashed')) and not trusted(dict(kind='other')) and not trusted(None)
    print('runner_record.py: 10 cases pass')


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']: test()
    else: print(json.dumps(outcome(sys.argv[1]), indent=1))
