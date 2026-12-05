"""Settings for the evaluation tools: where the toolkit, the run folders and the outputs are.

Every setting is an environment variable with a fallback. The fallbacks make the tools work from a GreenHatBoy
checkout out of the box: the toolkit (STK) is this checkout's own `tools/`.

| Variable        | What                                                       | Fallback                                       |
|-----------------|------------------------------------------------------------|------------------------------------------------|
| GHB             | a GreenHatBoy clone: its `runs/` are read, its commit noted | the checkout that holds this file              |
| EVAL_STK_ROOT   | a toolkit laid out as `<root>/eglog` and `<root>/stk`      | unset: use the two below                       |
| EVAL_EGLOG_DIR  | the folder holding eglog.py (and memfree.py, if you have it)| $GHB/tools/GrowingBlackBeans/eglog             |
| EVAL_STK_DIR    | the folder holding stk_score.py and stk_index.py           | $GHB/tools/stk                                 |
| EVAL_PKG        | a local folder of your own run folders, read besides GHB's | unset: GHB's runs only                         |
| EVAL_DIR        | where snapshots/, cycles/ and sealed/ are written; refused  | $EVAL_PKG/EVALUATION if EVAL_PKG is set, else  |
|                 | inside the GHB clone (snapshots carry local paths)          | ~/ghb-evaluation                               |
| GHB_SEAL_DIR    | the folder holding your private seal key (never shared)    | ~/.ghb-seal                                    |
| STK_ALPHA_ENV   | the control build's env.txt, for the scorer (STK's own)     | none: the scorer needs it                      |

Every path is resolved when read (review of #67): the steps run in other folders, so a relative path would point
elsewhere. Standard library only.
"""
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def _path(var, default):
    v = os.environ.get(var)
    return pathlib.Path(v).expanduser().resolve() if v else default


GHB = _path('GHB', HERE.parents[2])
_ROOT = _path('EVAL_STK_ROOT', None)
EGLOG_DIR = _path('EVAL_EGLOG_DIR', _ROOT / 'eglog' if _ROOT else GHB / 'tools/GrowingBlackBeans/eglog')
STK_DIR = _path('EVAL_STK_DIR', _ROOT / 'stk' if _ROOT else GHB / 'tools/stk')
PKG = _path('EVAL_PKG', None)
EVAL_DIR = _path('EVAL_DIR', PKG / 'EVALUATION' if PKG else pathlib.Path.home() / 'ghb-evaluation')
SEAL_DIR = _path('GHB_SEAL_DIR', pathlib.Path.home() / '.ghb-seal')
ALPHA_ENV = _path('STK_ALPHA_ENV', None)
MEMFREE = EGLOG_DIR / 'memfree.py'          # optional: not every toolkit has it
FRAME_SPLIT = GHB / 'tools/Vampinity/anatomy/frame_split.py'


def eval_dir():
    """EVAL_DIR for writing: refused inside the GHB clone, where one `git add -A` would publish snapshots that carry
    local paths (review of #67)."""
    try:
        EVAL_DIR.resolve().relative_to(GHB.resolve())
    except ValueError:
        return EVAL_DIR
    sys.exit(f'EVAL_DIR ({EVAL_DIR}) is inside the GHB clone ({GHB}); set EVAL_DIR to a folder outside it')


def use_eglog():
    """Make `import eglog` load the configured toolkit's eglog."""
    if str(EGLOG_DIR) not in sys.path:
        sys.path.insert(0, str(EGLOG_DIR))


def use_stk():
    """Make `import stk_score` load the configured toolkit's scorer."""
    if str(STK_DIR) not in sys.path:
        sys.path.insert(0, str(STK_DIR))


def is_ghb_run(path):
    """True when a run folder sits under the GHB clone's runs/ (else it is a local folder)."""
    try:
        pathlib.Path(path).resolve().relative_to((GHB / 'runs').resolve())
        return True
    except ValueError:
        return False


def ghb_author(path):
    """'ghb:<author>' for a run under GHB's runs/<author>/, else 'local'."""
    if not is_ghb_run(path):
        return 'local'
    rel = pathlib.Path(path).resolve().relative_to((GHB / 'runs').resolve())
    return 'ghb:' + rel.parts[0] if rel.parts else 'ghb'


def show():
    for k in ('GHB', 'EGLOG_DIR', 'STK_DIR', 'PKG', 'EVAL_DIR', 'SEAL_DIR', 'ALPHA_ENV', 'MEMFREE', 'FRAME_SPLIT'):
        v = globals()[k]
        print(f'{k:12} {v}' + ('' if v is None or pathlib.Path(v).exists() else '   (missing)'))


if __name__ == '__main__':
    show()
