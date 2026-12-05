"""evalconfig: the defaults find this checkout's own toolkit, the settings override them, and the tools import the
configured eglog and scorer. python3 -I -m unittest discover -s tools/GrowingBlackBeans/evaluation/tests"""
import json, os, pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parents[1]          # tools/GrowingBlackBeans/evaluation
CHECKOUT = HERE.parents[2]
VARS = ('GHB', 'EVAL_STK_ROOT', 'EVAL_EGLOG_DIR', 'EVAL_STK_DIR', 'EVAL_PKG', 'EVAL_DIR', 'GHB_SEAL_DIR', 'STK_ALPHA_ENV')


def probe(code, cwd=None, fail=False, **env):
    """Run code in a fresh interpreter with only the given settings, and return its JSON output (or, with fail=True,
    its stderr from a non-zero exit)."""
    e = {k: v for k, v in os.environ.items() if k not in VARS}
    e.update(env)
    r = subprocess.run([sys.executable, '-I', '-c', f'import sys; sys.path.insert(0, {str(HERE)!r}); ' + code],
                       env=e, capture_output=True, text=True, cwd=cwd or tempfile.gettempdir())
    if fail:
        if not r.returncode: raise AssertionError('expected a refusal, got: ' + r.stdout)
        return r.stderr
    if r.returncode:
        raise AssertionError(r.stderr)
    return json.loads(r.stdout)


class Defaults(unittest.TestCase):
    def test_defaults_are_this_checkout(self):
        got = probe('import evalconfig as c, json; print(json.dumps({k: str(getattr(c, k)) for k in '
                    '("GHB", "EGLOG_DIR", "STK_DIR", "PKG", "SEAL_DIR", "ALPHA_ENV")}))')
        self.assertEqual(pathlib.Path(got['GHB']), CHECKOUT)
        self.assertEqual(pathlib.Path(got['EGLOG_DIR']), CHECKOUT / 'tools/GrowingBlackBeans/eglog')
        self.assertEqual(pathlib.Path(got['STK_DIR']), CHECKOUT / 'tools/stk')
        self.assertEqual(got['PKG'], 'None')
        self.assertEqual(got['ALPHA_ENV'], 'None')
        self.assertEqual(pathlib.Path(got['SEAL_DIR']), pathlib.Path.home() / '.ghb-seal')

    def test_eval_dir_default_is_outside_the_clone(self):
        got = probe('import evalconfig as c, json; print(json.dumps(str(c.EVAL_DIR)))', cwd=str(CHECKOUT))
        self.assertEqual(pathlib.Path(got), pathlib.Path.home() / 'ghb-evaluation')

    def test_stk_root_and_overrides(self):
        with tempfile.TemporaryDirectory() as td:
            td = str(pathlib.Path(td).resolve())
            got = probe('import evalconfig as c, json; print(json.dumps([str(c.EGLOG_DIR), str(c.STK_DIR), str(c.EVAL_DIR), str(c.SEAL_DIR)]))',
                        EVAL_STK_ROOT=td, EVAL_PKG=td, GHB_SEAL_DIR=td + '/keys')
            self.assertEqual(got, [td + '/eglog', td + '/stk', td + '/EVALUATION', td + '/keys'])

    def test_relative_paths_resolve_where_set(self):
        # review of #67: the steps run with cwd=OUT, so a relative STK_ALPHA_ENV or EVAL_DIR must be resolved where it was set
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td).resolve(); (td / 'envs').mkdir(); (td / 'envs/play.env.txt').write_text('X=1\n')
            got = probe('import evalconfig as c, json; print(json.dumps([str(c.ALPHA_ENV), str(c.EVAL_DIR)]))', cwd=str(td),
                        STK_ALPHA_ENV='envs/play.env.txt', EVAL_DIR='../ev')
            self.assertEqual(got, [str(td / 'envs/play.env.txt'), str(td.parent / 'ev')])

    def test_eval_dir_inside_the_clone_refused(self):
        # review of #67: snapshots carry local paths, so EVAL_DIR may not sit where `git add -A` would take it
        err = probe('import seal', fail=True, EVAL_DIR=str(CHECKOUT / 'evaluation'))
        self.assertIn('inside the GHB clone', err)
        err = probe('import snapshot', fail=True, EVAL_DIR='evaluation', STK_ALPHA_ENV=str(CHECKOUT / 'README.md'), cwd=str(CHECKOUT))
        self.assertIn('inside the GHB clone', err)

    def test_seal_uses_settings(self):
        with tempfile.TemporaryDirectory() as td:
            td = str(pathlib.Path(td).resolve())
            got = probe('import seal, json; print(json.dumps([str(seal.PRIV), str(seal.PUB)]))', GHB_SEAL_DIR=td, EVAL_DIR=td + '/ev')
            self.assertEqual(got, [td + '/seal-private.pem', td + '/ev/sealed/seal-public.pem'])


class ToolkitImports(unittest.TestCase):
    """The tools load the toolkit the settings point at (by default this checkout's tools/)."""

    def test_eglog_from_config(self):
        got = probe('import corpus_read, eglog, json; print(json.dumps(eglog.__file__))')
        self.assertEqual(pathlib.Path(got), CHECKOUT / 'tools/GrowingBlackBeans/eglog/eglog.py')

    def test_stk_score_from_config(self):
        got = probe('import stk_spans, json; S = stk_spans.S; print(json.dumps([S.__file__, '
                    'all(hasattr(S, f) for f in ("window_value", "score_run", "load_windows"))]))')
        self.assertEqual(pathlib.Path(got[0]), CHECKOUT / 'tools/stk/stk_score.py')
        self.assertTrue(got[1], 'stk_score lacks a function stk_spans wraps')

    def test_frame_split_exists(self):
        got = probe('import evalconfig as c, json; print(json.dumps(c.FRAME_SPLIT.exists()))')
        self.assertTrue(got)


class RunSources(unittest.TestCase):
    def test_ghb_runs_kept_before_local_copies(self):
        with tempfile.TemporaryDirectory() as td:
            g = pathlib.Path(td) / 'ghb'; (g / 'runs/someone/2026-12-01-runX').mkdir(parents=True)
            local = pathlib.Path(td) / 'mine/runX'
            got = probe(f'import content_dups as d, evalconfig as c, json; xs = sorted([{str(local)!r}, {str(g / "runs/someone/2026-12-01-runX")!r}], key=d.keep_order); '
                        'print(json.dumps([xs, [c.ghb_author(x) for x in xs]]))', GHB=str(g))
            self.assertEqual(got[1], ['ghb:someone', 'local'])


if __name__ == '__main__':
    unittest.main()
