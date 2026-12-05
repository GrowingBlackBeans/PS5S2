"""Shared definitions for the evaluation tools (4 Dec 2026; era rule v2 for cycle 2)."""
import datetime, json, re

ALPHA_KEY = '01.219.028 (Nov 14 2026 23:24:15)'
ALPHA_DATE = datetime.datetime(2026, 11, 14, 23, 24, 15)
_VER = re.compile(r'(01\.\d{3}\.\d{3})\s*\((\w{3})\s+(\d{1,2})\s+(\d{4})\s+(\d\d):(\d\d):(\d\d)\)')
_MON = {m: i for i, m in enumerate(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'], 1)}


def _version(*texts):
    """(version, build datetime) from the first text that holds a dated version string, else (version or '', None)."""
    plain = ''
    for t in texts:
        if not t: continue
        if t.startswith('{'):
            try: t = json.loads(t).get('version') or ''
            except Exception: t = ''
        m = _VER.search(t)
        if m:
            return m.group(1), datetime.datetime(int(m.group(4)), _MON[m.group(2)], int(m.group(3)), int(m.group(5)), int(m.group(6)), int(m.group(7)))
        v = re.match(r'01\.\d{3}\.\d{3}', t)
        if v and not plain: plain = v.group(0)
    return plain, None


def era(r):
    """Era of a corpus-joined row (v2, 4 Dec 2026).
    A  the alpha T186 control build (01.219.028 built 14 Nov 23:24:15, or the tag T186)
    B  later 01.219.028 builds (built after the alpha, or tags T187 and up)
    C  01.219.9xx builds (9-20 Nov, mostly frame-ahead)
    D  earlier builds: 01.219.020, 01.219.028 built before the alpha, tags T71-T185
    E  no build information at all (and the run folder is dated from 14 Nov on, or undated)
    v1 read only the first 10 characters of eglog's build and missed T tags and packed build records: 758 runs fell to E.
    """
    key = r.get('s_build_key') or ''
    tag = re.fullmatch(r'T(\d+)\w*', key)
    if tag:
        n = int(tag.group(1))
        if n == 186: return 'A alpha T186 (01.219.028, 14 Nov)'
        return 'B later 01.219.028 builds (15 Nov on)' if n > 186 else 'D earlier builds (01.219.020, T71-T185, to 14 Nov)'
    ver, when = _version(key, r.get('build') or '')
    if ver.startswith('01.219.9'): return 'C 01.219.9xx builds (gbb/W, 9-20 Nov)'
    if ver == '01.219.028' and when:
        if when == ALPHA_DATE: return 'A alpha T186 (01.219.028, 14 Nov)'
        return 'B later 01.219.028 builds (15 Nov on)' if when > ALPHA_DATE else 'D earlier builds (01.219.020, T71-T185, to 14 Nov)'
    if ver.startswith('01.219.020') or ver.startswith('01.000'): return 'D earlier builds (01.219.020, T71-T185, to 14 Nov)'
    d = re.search(r'/(20\d\d)-(\d\d)-(\d\d)-', r.get('path') or '')
    if d and datetime.date(int(d.group(1)), int(d.group(2)), int(d.group(3))) < datetime.date(2026, 11, 14):
        return 'D earlier builds (01.219.020, T71-T185, to 14 Nov)'
    return 'E unidentified build'


def cache_group(r):
    """The scorer's cache class, split when 'warm' runs didn't load the driver cache (cycle-1 finding X3)."""
    c = r.get('s_cache_class') or '?'
    if c == 'warm' and (r.get('s_driver_cache_loaded') or '') in ('False', 'false', '0'):
        return 'warm store, driver cold'
    return c
