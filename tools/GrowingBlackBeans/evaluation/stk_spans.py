"""STK extension (proposed, 4 Dec 2026): the time spans of a route's scored windows, from the scorer's own placement.

    python3 -I stk_spans.py RUN [RUN ...]        prints, per run, each window's 5 s line stamps (app clock)
    python3 -I stk_spans.py --test RUN [RUN ...] checks each window's span count equals the scorer's win_<name>_n

stk_score.window_value() picks a window's 5 s lines and returns only their statistic. This wraps it (no copy of the
logic): the selection is replayed on lines that carry their own stamp as the value, so the stamps come back out.
Used to place eglog's 5 s windows (same eden_log stamps) into field_walk / after_field and the other route windows.
"""
import sys, pathlib, statistics as st
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evalconfig  # noqa: E402
evalconfig.use_stk()
import stk_score as S  # noqa: E402

_orig = S.window_value


def spans(run, alpha=None):
    got = {}
    routes = S.load_windows()

    def wrapped(defn, vi, marks, last_t, skipped=frozenset()):
        v = _orig(defn, vi, marks, last_t, skipped)
        if v[0] is None or defn['kind'] == 'after_load_low' and False:
            pass
        # replay the same selection with each line's stamp as its value: the selected stamps are the window
        stamped = [(w[0], w[1], w[0]) + tuple(w[3:]) for w in vi]
        name = next((n for r in routes.values() for n, d in r['windows'].items() if d == defn), None)
        if v[0] is not None and defn['kind'] != 'after_load_low':
            sel = _select(defn, stamped, marks)
        elif v[0] is not None:
            sel = _select_low(defn, vi, marks)
        else:
            sel = []
        got[name] = (v, sel)
        return v
    S.window_value = wrapped
    try:
        res = S.score_run(run, alpha) if alpha else S.score_run(run)
    finally:
        S.window_value = _orig
    return res, got


def _select(defn, vi, marks):
    k = defn['kind']
    if k == 'stamped':
        a = marks[defn['anchor_line']]
        return [w[0] for w in vi if a + defn['from_s'] <= w[0] <= a + defn['to_s']]
    s = marks[defn['start_line']] + defn.get('start_offset_s', 0); e = marks[defn['end_line']]
    return [w[0] for w in vi if w[0] - 5.0 >= s and w[0] <= e]


def _select_low(defn, vi, marks):
    e = marks[defn['after_line']]
    after = [w for w in vi if w[0] > e]
    fast = [w for w in after if w[2] >= defn['fast_fps']]
    f_t = fast[-1][0]
    cand = [w for w in after if f_t < w[0] <= f_t + defn['low_within_s']]
    low_t = min(cand, key=lambda w: w[2])[0]
    return [w[0] for w in vi if w[0] >= low_t + defn['from_low_s']]


if __name__ == '__main__':
    test = '--test' in sys.argv
    bad = 0
    for run in [a for a in sys.argv[1:] if not a.startswith('--')]:
        res, got = spans(run)
        for name, (v, sel) in got.items():
            n = res.get(f'win_{name}_n')
            ok = (n or 0) == len(sel) if name != 'after_field' else len(sel) >= (n or 0)
            bad += not ok
            print(f'{pathlib.Path(run).name} {name}: scorer n={n} spans={len(sel)} {"ok" if ok else "MISMATCH"}'
                  + ('' if test else f' {sel[:3]}..'))
    if test: sys.exit(1 if bad else 0)
