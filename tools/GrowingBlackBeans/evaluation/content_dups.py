"""Content duplicates among the runs read: the same 5 s frame lines (stamps dropped), as Fable de-duplicated.
python3 -I content_dups.py  -> prints counts; writes content-dups.txt (the extra copies, id|source)."""
import csv, gzip, hashlib, pathlib, collections, sys
from multiprocessing import Pool
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evalconfig  # noqa: E402


def keep_order(path):
    """Which copy of a duplicated run to keep: a GHB run before a local folder, then by path."""
    return (not evalconfig.is_ghb_run(path), path)


def dig(r):
    d = pathlib.Path(r['path']); f = d / 'eden_log.txt'
    try:
        fh = open(f, 'rb') if f.exists() else gzip.open(d / 'eden_log.txt.gz', 'rb')
        h = hashlib.sha1(); n = 0
        for l in fh:
            if b'nx2:vi2 5 s:' in l: h.update(l.split(b']', 1)[-1]); n += 1
        return r['path'], (h.hexdigest() if n else 'none')
    except Exception: return r['path'], 'err'
if __name__ == '__main__':
    c = list(csv.DictReader(open('corpus-joined.csv')))
    with Pool(8) as p: out = p.map(dig, c, chunksize=8)
    by = collections.defaultdict(list)
    for k, h in out: by[h].append(k)
    groups = {h: v for h, v in by.items() if h not in ('none', 'err') and len(v) > 1}
    extra = {x for v in groups.values() for x in sorted(v, key=keep_order)[1:]}
    print('runs', len(c), 'no 5 s lines', len(by.get('none', [])), 'extra copies', len(extra))
    print(collections.Counter(tuple(sorted(evalconfig.ghb_author(x) for x in v)) for v in groups.values()).most_common(6))
    if pathlib.Path('places.csv').exists():
        pl = {r['path'] for r in csv.DictReader(open('places.csv')) if r['place'] == 'field_walk' and r['era_group'].startswith('A')}
        print('alpha field_walk runs that are extra copies:', len(pl & extra), 'of', len(pl))
    open('content-dups.txt', 'w').write('\n'.join(sorted(extra)))
    open('digests.tsv', 'w').write(''.join(f'{k}\t{h}\n' for k, h in sorted(out)))  # the manifest's run list
