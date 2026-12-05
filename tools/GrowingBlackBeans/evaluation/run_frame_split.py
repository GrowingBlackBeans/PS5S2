"""Vampinity's frame_split.py (GHB tools/Vampinity/anatomy) over every field-route run, on the scorer's own spans
(stk_spans.py): field_walk and after_field. Writes frame-split.csv. python3 -I run_frame_split.py"""
import csv, json, subprocess, sys, pathlib
from multiprocessing import Pool
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import stk_spans, evalconfig  # noqa: E402
FS = str(evalconfig.FRAME_SPLIT)  # in the GreenHatBoy clone ($GHB)
def job(r):
    out = []
    try:
        _, got = stk_spans.spans(r['path'])
    except Exception: return out
    log = next((str(p) for p in (pathlib.Path(r['path']) / 'eden_log.txt', pathlib.Path(r['path']) / 'eden_log.txt.gz') if p.exists()), None)
    for name, (v, sel) in got.items():
        if not sel or not log: continue
        p = subprocess.run([sys.executable, '-I', FS, log, str(min(sel) - 5), str(max(sel)), '--json'], capture_output=True, text=True)
        try: j = json.loads(p.stdout)
        except Exception: continue
        out.append(dict(id=r['id'], source=r['source'], era_group=r['era_group'], place=name, profiled=r['profiled'], **(j.get('mean') or {})))
    return out
if __name__ == '__main__':
    pl = {}
    for r in csv.DictReader(open('places.csv')): pl[r['path']] = r
    runs = [dict(r, path=c['path']) for c in csv.DictReader(open('corpus-joined.csv')) for r in [pl.get(c['path'])] if r and r['route'] == 'field-to-past-field']
    rows = []
    with Pool(8) as p:
        for o in p.imap_unordered(job, runs, chunksize=4): rows += o
    keys = sorted({k for o in rows for k in o})
    w = csv.DictWriter(open('frame-split.csv', 'w', newline=''), fieldnames=keys); w.writeheader(); w.writerows(rows)
    print(len(runs), 'runs,', len(rows), 'rows')
