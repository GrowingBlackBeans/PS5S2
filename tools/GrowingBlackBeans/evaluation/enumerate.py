"""Every run folder in the corpus: GHB runs/<author>/<date>-<id>/ and every local folder holding an eden_log.
python3 -I enumerate.py GHB [PKG] > runs-found.tsv   (source, id, path, has_eden, has_stderr, dup_of)
PKG (optional) is a local folder of your own run folders; it is searched whole, minus the evaluation folder itself.
A duplicate is the same id AND the same last eden_log stamp (packing keeps stamps; a rerun under the same name has
other stamps, so it is kept). 4 Dec fix: id alone merged reruns (I1's void sitting hid its rerun)."""
import sys, pathlib, re, gzip
G = pathlib.Path(sys.argv[1]); P = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
STAMP = re.compile(rb'^\[\s*([0-9.]+)\]')
def logs(d): return any((d / f).exists() for f in ('eden_log.txt', 'eden_log.txt.gz')), any((d / f).exists() for f in ('stderr.log', 'stderr.log.gz'))
def last_stamp(d):
    f = d / 'eden_log.txt'
    try:
        fh = open(f, 'rb') if f.exists() else gzip.open(d / 'eden_log.txt.gz', 'rb')
        last = None
        for l in fh:
            m = STAMP.match(l)
            if m: last = m.group(1)
        return last.decode() if last else ''
    except Exception: return ''
rows, sig = [], {}
for d in sorted((G / 'runs').glob('*/*')):
    if not d.is_dir(): continue
    rid = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', d.name); e, s = logs(d); k = (rid, last_stamp(d))
    dup = sig.get(k, '') if k[1] else ''
    sig.setdefault(k, str(d)); rows.append(('ghb:' + d.parent.name, rid, str(d), e, s, dup))
for f in (sorted(list(P.rglob('eden_log.txt')) + list(P.rglob('eden_log.txt.gz'))) if P else []):
    d = f.parent
    if 'corpus' in d.parts or 'EVALUATION' in d.parts or 'evaluation' in d.parts: continue
    rid = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', re.sub(r'^run\d+-', '', d.name)); e, s = logs(d); k = (rid, last_stamp(d))
    dup = sig.get(k, '') if k[1] else ''
    sig.setdefault(k, str(d)); rows.append(('local', rid, str(d), e, s, dup))
for r in rows: print('\t'.join(map(str, r)))
