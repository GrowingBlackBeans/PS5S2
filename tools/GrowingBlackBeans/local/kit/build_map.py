"""Phase 4, every line of the control in exactly one box. python3 -I build_map.py <PKG>
Writes ../PHASE4-LEFT.html (the map) and ../PHASE4-LINES.md (line -> box). Change the boxes here and rerun."""
import sys, re, json, math, html, pathlib, collections
H = pathlib.Path(__file__).resolve().parent
P = pathlib.Path(sys.argv[1])
R = {r['name']: r for r in json.loads((H / 'ledger27.json').read_text())['rows']}
C = [l.strip().split('=', 1)[0] for l in (P / 'env-control/env.txt').read_text().split('\n') if re.match('[A-Z]', l)]
MIN = 12.9                      # console minutes a start, median of 22 gaps on 21-22 Nov
def hrs(n): return n * MIN / 60
def fam(*fs, p=None, store=None):
    return [n for n in C if n in R and R[n]['family'] in fs and (p is None or R[n]['phase4'] in p)
            and (store is None or R[n]['own_shader_store'] == store)]
def lo(h): return f'{h:.0f}' if h >= 3 else f'{h:.1f}'

# box: id, title, state, what it takes, (starts low, high), extra hours (low, high), lines, note
# states: done, now, ready, desk, blocked, you, theirs, opt
LANES = []
def lane(key, title, sub, *boxes): LANES.append((key, title, sub, boxes))
def box(i, title, state, take, lines=(), starts=(0, 0), extra=(0, 0), note=''):
    return dict(i=i, t=title, s=state, take=take, l=list(lines), n=starts, x=extra, note=note)

lane('0', 'Already explained', 'No more starts',
 box('0a', 'Verdict holds, log line or test harness', 'done', 'Nothing to run',
     [n for n in C if (n in R and R[n]['phase4'] == 'skip' and n != 'EDEN_UP_LOAD_HOLD_FREE_MIB'
       and not n.startswith('EDEN_UP_PACK_PRESSURE_')) or n in ('EDEN_TEST_BOOT', 'EDEN_TEST_SCRIPT')]),
 box('0b', 'Guest swap: the swapper', 'done', 'M1A: off crashed 3 of 3 clean starts',
     ['EDEN_GUEST_SWAP'], note='Controls were from the day before, so the ledger should say "needed, a clear lead".'),
 box('0c', 'Guest swap: pressure pack', 'done', 'M1A-S: ~300 MiB more at the black',
     ['EDEN_UP_PACK_PRESSURE_MS', 'EDEN_UP_PACK_PRESSURE_MIB', 'EDEN_UP_PACK_PRESSURE_COLD_S']),
 box('0d', 'Guest swap: swap ahead, cold time', 'done', 'M1A-S: screened, no harm seen',
     ['EDEN_GUEST_SWAP_AHEAD_MIB', 'EDEN_GUEST_SWAP_COLD_S'], note='Swap ahead at 2048 is also needed on 13.x (17 Nov).'))

lane('1', 'Finish what is running', 'Today',
 box('1a', 'R×C: pack on refusal and reclaim', 'now', '1 start left: C4r (C4 booted cold). 6, 10, 11 against 101, 26, 66, 26',
     ['EDEN_UP_PACK_ON_REFUSAL', 'EDEN_GUEST_SWAP_RECLAIM'], (1, 1)),
 box('1b', 'Write R×C up', 'blocked', 'Ready: runs packed, doc and posts generate when C4r lands'),
 box('1c', 'Scorer: refusal count (PR #35)', 'theirs', "Vampinity's review, then install it locally"),
 box('1d', 'Scorer 10: frame in the load, crash copies', 'you', 'Committed locally, PR text ready',
     note='Wanted before batch A: the present number times the save loading.'))

lane('2', 'Desk work before more console time', 'Cheap, and it can remove starts',
 box('2a', 'Agree the redraft with Vampinity', 'theirs', 'Two questions posted on D2, 22 Nov'),
 box('2b', 'Never fired on this route', 'done', 'Checked 22 Nov: 0 in 12 warm and 6 cold controls',
     ['EDEN_UP_HEAP_RESCUE', 'RADV_PS5_INTERNAL_RESERVE_MIB', 'EDEN_UP_VK_OOM_RETRY', 'EDEN_UP_GPU_BADALLOC_BACKSTOP']),
 box('2c', 'Guards this route can barely show', 'done', 'Checked 22 Nov: lend under floor acted in 3 of 12',
     ['EDEN_JIT_RESERVE_LEND', 'EDEN_UP_JIT_LEND_UNDER_FLOOR']),
 box('2d', 'Not reached, or never fired', 'done', 'Checked 22 Nov in the source and 18 controls',
     [n for n in C if n in R and R[n]['phase4'] == 'reach first' and not R[n]['family'].startswith('memory')
      and n not in ('EDEN_UP_IR_FREE_RUNTIME', 'EDEN_JIT_CACHE_MIB')]),
 box('2e', 'Guards outside memory', 'done', 'Checked 22 Nov: none fired',
     ['EDEN_NX2_PIPELINE_FAIL_SOFT', 'EDEN_NX2_UPLOAD_CAP_MIB', 'EDEN_UP_CACHE_KEEP_GOOD', 'EDEN_NX2_DEFER_WRITEBACK_OOM']),
 box('2f', 'Batch kit', 'done', 'Written and tested; no folders until Vampinity answers',
     note='Would have caught both faults in the prepared R×C folders.'))

lane('3', 'M1B-F redrafted: memory', 'Each batch brings 12 controls of its own',
 box('3a', 'Batch A: load hold', 'ready', '4 starts',
     ['EDEN_UP_LOAD_HOLD', 'EDEN_UP_LOAD_HOLD_FREE_MIB'], (4, 4)),
 box('3b', 'Batch A: heap hold at load', 'ready', '4 starts',
     ['EDEN_UP_HEAP_HOLD_AT_LOAD', 'EDEN_UP_HEAP_HOLD_REFILL_MIB', 'EDEN_UP_HEAP_HOLD_SPARE_MIB'], (4, 4)),
 box('3c', 'Batch A: drain, the one family arm', 'ready', '4 starts',
     ['EDEN_UP_PRESSURE_DRAIN', 'EDEN_UP_PRESSURE_DRAIN_PENDING_MIB', 'EDEN_UP_DRAIN_AT_AREA'], (4, 4)),
 box('3d', 'Batch A: its controls', 'ready', '12 starts, interleaved', starts=(12, 12)),
 box('3e', 'Batch B: reserve floor', 'ready', '4 starts', ['EDEN_GUEST_RESERVE_FLOOR'], (4, 4)),
 box('3f', 'Batch B: reserved tables', 'ready', '4 starts', ['EDEN_UP_RESERVE_TABLES'], (4, 4)),
 box('3g', 'Batch B: DMA scratch', 'ready', '4 starts', ['EDEN_UP_DMA_SCRATCH_MIB'], (4, 4)),
 box('3h', 'Batch B: its controls', 'ready', '12 starts, interleaved', starts=(12, 12)),
 box('3i', 'Batch C: table reserve', 'ready', '4 starts; taken in 1 of 9 controls', ['EDEN_UP_TABLE_RESERVE'], (4, 4)),
 box('3j', 'Batch C: scratch release', 'ready', '4 starts; can only show harm', ['EDEN_AREA_CHANGE_SCRATCH_RELEASE'], (4, 4)),
 box('3k', 'Batch C: keep arenas', 'ready', '4 starts; can only show harm', ['EDEN_HEAP_KEEP_ARENAS'], (4, 4)),
 box('3l', 'Batch C: report thread', 'ready', '4 starts; can only show harm', ['EDEN_MEMORY_REPORT_THREAD'], (4, 4)),
 box('3m', 'Batch C: its controls', 'ready', '12 starts, interleaved', starts=(12, 12)),
 box('3n', 'Waits: one probe start', 'ready', 'Control + EDEN_UP_FAULT_LOG=1, to see which waits happen', starts=(1, 1),
     note='Our control lacks that log line, so "never acted" was not shown for the waits.'),
 box('3o', 'Batch D: waits, one at a time', 'blocked', '0-4 arms, set by the probe; 0-28 starts',
     ['EDEN_UP_GUEST_WRITE_WAIT_MS', 'EDEN_UP_JIT_COMMIT_WAIT_MS', 'EDEN_UP_NEW_WAIT_MS', 'EDEN_UP_BLOCK_WAIT_TRIM'], (0, 28)))

TEX = ['EDEN_NX2_TRANSCODE_WAIT', 'EDEN_UP_AREA_BUDGET', 'EDEN_UP_STALE_TARGETS', 'EDEN_UP_TC_SHORT_COLLECT',
       'EDEN_UP_TC_OOM_SPARE_FRAMES']
lane('4', 'Everything else, same store', 'Groups of up to 4, one per family: 6-10 groups, run twice',
 box('4a', 'Driver cache writes', 'ready', '5 units, or 1 if Vampinity accepts one arm',
     ['EDEN_UP_DRIVER_CACHE_EVERY', 'MESA_SHADER_CACHE_MAX_SIZE', 'RADV_PS5_DISK_CACHE_SKIP_KNOWN',
      'RADV_PS5_DISK_CACHE_PUT_NEW', 'RADV_PS5_DISK_CACHE_ZLIB_LEVEL']),
 box('4b', 'Pipelines', 'ready', '5 units',
     ['EDEN_UP_PREP_UNREAD_HANDLE', 'EDEN_PIPELINE_MEMORY_GATE_MIB', 'EDEN_PIPELINE_MEMORY_GATE_MS',
      'EDEN_PIPELINE_MEMORY_GATE_WORKERS', 'EDEN_UP_SHADER_REMOVAL_REFRESH', 'EDEN_UP_KEEP_BOOT_PIPELINES',
      'EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB', 'EDEN_UP_FIRST_START_LIST_WRITE']),
 box('4c', 'Texture cache', 'ready', '5 units', TEX),
 box('4d', 'Game patches', 'ready', '3 units; dynamic fps goes last, it broke a start once',
     ['EDEN_NX2_OOT_DYNAMIC_FPS', 'EDEN_UP_OOT_FAST_LOOKUP', 'EDEN_UP_OOT_POLL_BACKOFF']),
 box('4e', 'Threads', 'ready', '2 units',
     ['EDEN_PS5_PIN', 'EDEN_PS5_PLACE', 'EDEN_UP_FRITCHII_WIDEAFF']),
 box('4f', 'JIT, mesh, loading', 'ready', '3 units',
     ['EDEN_JIT_DISPATCH_BITS', 'EDEN_NX2_RADV_MESH_COMPUTE_LATE_DEREFS', 'EDEN_NUP_CACHE_MIB']),
 box('4g', 'The groups, first mix', 'blocked', '6-10 groups of 4 starts, 2-3 batches with controls', starts=(48, 76)),
 box('4h', 'Second mix', 'blocked', 'New partners, 2 starts a group, own controls', starts=(24, 44)),
 box('4j', 'Put back by the reach check', 'ready', '2 units: both act',
     ['EDEN_UP_IR_FREE_RUNTIME', 'EDEN_JIT_CACHE_MIB']),
 box('4i', 'Drain at exit, judged on quits', 'ready', '4 starts, inside one of those batches',
     ['RADV_PS5_DISK_CACHE_DRAIN_EXIT'], (4, 4)))

STORE = [
 ('5a', 'Memory store names', ['EDEN_GMMU_SPARSE', 'EDEN_PS5_LAZY_PRESENT'], 2),
 ('5b', 'Shader matrix', ['EDEN_NX2_TENSOR', 'EDEN_NX2_TENSOR_ONLY', 'EDEN_NX2_TENSOR_BACKGROUND', 'EDEN_NX2_NET_BARRIER'], 3),
 ('5c', 'Shader pointers', ['EDEN_NX2_TABLE_POOL_MIB', 'EDEN_NX2_PAIRED_POINTERS', 'EDEN_NX2_NATIVE_TABLES'], 3),
 ('5d', 'Command lists', ['EDEN_NX2_FETCH_COUNT', 'EDEN_GBB_TRUST_COPY', 'EDEN_NX2_RESNAPSHOT'], 2),
 ('5e', 'Buffer cache', ['EDEN_NX2_DOWNLOAD_GUARDS', 'EDEN_STREAM_RING_MIB', 'EDEN_UP_FRITCHII_GRHAND'], 3),
 ('5f', 'Texture cache', ['EDEN_NX2_TRANSCODE_KEEP_MIB', 'EDEN_NX2_TRANSCODE_THREADS', 'EDEN_TC_SCRATCH_KEEP_MIB'], 3),
 ('5g', 'Pipelines', ['EDEN_NX2_PIPELINE_WORKERS', 'EDEN_UP_SHADER_PREP_SOURCE_STAMP', 'EDEN_UP_CANONICAL_KEYS'], 3),
 ('5h', 'Upscale', ['EDEN_NX2_UPSCALE_SAME_SIZE'], 1)]
UNITS = sum(u for *_, u in STORE); NS = math.ceil(UNITS / 3); SB = math.ceil(NS / 3)
lane('5', 'Lines that need a shader store of their own', f'{UNITS} units, 2-3 to a store: {NS} stores at ~2 h each',
 *[box(i, t, 'ready', f'{u} unit' + ('s' if u > 1 else ''), l,
       note=('Canonical keys is a correction: the ledger says no store change, the alpha adds it to the stamp.' if i == '5g' else ''))
   for i, t, l, u in STORE],
 box('5i', 'Build the stores', 'blocked', f'{NS} stores, about {2 * NS} h', extra=(2 * NS, 2 * NS)),
 box('5j', 'Run the store groups', 'blocked', f'{NS} groups of 4 starts, {SB} batches of controls',
     starts=(4 * NS + 12 * SB, 4 * NS + 12 * SB)))

lane('6', 'The field route cannot answer these', 'Each needs another route or instrument; not costed',
 box('6a', 'Changes what is drawn', 'blocked', 'Needs the picture stage or your eye on captures',
     ['EDEN_NX2_OOT_MAX_RESOLUTION', 'EDEN_NX2_OOT_VISUAL_WORKAROUND', 'EDEN_NX2_RADV_MESH_COMPUTE']),
 box('6b', 'Acts only in movies', 'blocked', 'Needs the baseline route and a store',
     ['EDEN_NX2_AV1_THREADS', 'EDEN_NX2_AV1_FRAME_DELAY']),
 box('6c', 'Acts after ~9 minutes of play', 'blocked', 'Needs a long start',
     ['EDEN_KERNEL_RESOURCE_MIB']))

W = [n for n in C if n in R and R[n]['phase4'] == 'weak verdict']
def weak(*fs): return [n for n in W if R[n]['family'] in fs]
WF = [('7a', 'JIT set', weak('JIT')),
      ('7b', 'Memory', [n for n in W if R[n]['family'].startswith('memory')]),
      ('7c', 'Texture and buffer cache', weak('texture cache', 'buffer cache')),
      ('7d', 'Picture and mesh', weak('picture', 'driver: mesh')),
      ('7e', 'Movies and loading', weak('movies', 'loading')),
      ('7f', 'Pipelines', weak('pipelines')),
      ('7g', 'Queries, upscale, one log', weak('queries', 'upscale', 'logs'))]
lane('7', 'Weak verdicts: re-open or accept?', 'The ledger leaves this call to you; not costed',
 *[box(i, t, 'you', f'{len(l)} line' + ('s' if len(l) != 1 else '') + ' with a 1-2 start or old-build verdict', l) for i, t, l in WF])

lane('8', 'Open questions on the roadmap', 'Not switch lines',
 box('8a', 'Memory after the field', 'blocked', 'Answered through lanes 1 and 3'),
 box('8b', 'Memory wears down in play', 'you', 'A long-session check, parked; two play logs so far'),
 box('8c', 'Shaders built despite the store', 'desk', 'What else the cache carries; the stalls'),
 box('8d', 'Park wait, docked', 'theirs', "Vampinity's pair, 6 against 6"),
 box('8e', 'Baseline village runs at two speeds', 'you', 'Tabled 17 Nov'),
 box('8f', 'What the logging itself costs', 'opt', 'Optional: one group, 4 starts in any batch', extra=(0, 0)))

lane('9', 'Close the phase', 'Last',
 box('9a', 'Split whatever moved', 'blocked', 'About 20 starts (4 h) for each; number unknown'),
 box('9b', 'All quiet lines off together', 'blocked', '4 against 4, catches pairs', starts=(8, 8)),
 box('9c', 'Docked read of memory lines that clear', 'theirs', "Vampinity's half of phase 4"),
 box('9d', 'A verdict on every line', 'blocked', 'Ledger and SWITCHES.md rows, a runs PR per batch'),
 box('9e', 'Phase 4 met', 'blocked', 'No control switch unexplained'))

# ---- memory first (the user, 22 Nov): committed is lanes 1-2 and batches A and B; the rest is decided after batch B
COMMIT = {'3a', '3b', '3c', '3d', '3e', '3f', '3g', '3h'}
for key, _, _, bs in LANES:
    for b in bs:
        if key not in '012' and b['s'] != 'done' and b['i'] not in COMMIT and b['s'] != 'theirs': b['s'] = 'later'
        if b['i'] == '1c': b.update(s='done', take='Merged 22 Nov, installed locally')
NOW = sum(b['n'][1] for key, _, _, bs in LANES for b in bs if key in '12' or b['i'] in COMMIT)

# ---- the check: every line once
seen = collections.Counter(n for *_, bs in LANES for b in bs for n in b['l'])
miss = [n for n in C if n not in seen]; dup = [n for n, v in seen.items() if v > 1]; alien = [n for n in seen if n not in C]
assert not (miss or dup or alien), dict(missing=miss, doubled=dup, not_in_control=alien)
assert len(C) == len(set(C)) == sum(seen.values())

def tot(key):
    bs = next(l[3] for l in LANES if l[0] == key)
    s = [sum(b['n'][k] for b in bs) for k in (0, 1)]
    h = [hrs(s[k]) + sum(b['x'][k] for b in bs) for k in (0, 1)]
    return sum(len(b['l']) for b in bs), s, h
T = {l[0]: tot(l[0]) for l in LANES}
S = [sum(T[k][1][j] for k in T) for j in (0, 1)]; HR = [sum(T[k][2][j] for k in T) for j in (0, 1)]
DONE = sum(len(b['l']) for *_, bs in LANES for b in bs if b['s'] == 'done')
def rng(a, b, f=str): return f(a) if f(a) == f(b) else f'{f(a)}-{f(b)}'

WORD = dict(done='done', now='running', ready='to run', desk='desk', blocked='waits on an earlier box',
            you='your call', later='decide after batch B', theirs="Vampinity's move", opt='optional')
def short(n): return re.sub(r'^(EDEN_UP_|EDEN_NX2_|EDEN_GBB_|EDEN_|RADV_PS5_)', '', n)
e = html.escape
o = ['''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Phase 4: what is left</title><style>
:root{--bg:#F7F8F6;--fg:#1A201D;--f2:#4A534E;--line:#DEE3DF;--card:#fff}
*{box-sizing:border-box}body{margin:0;padding:24px 16px;background:var(--bg);color:var(--fg);font:14px/1.4 system-ui,sans-serif}
main{max-width:1120px;margin:auto}h1{font-size:22px;font-weight:600;margin:0}h2{font-size:16px;margin:0}
.sub{color:var(--f2);margin:3px 0 0}.top,.key{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.num{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 14px}.num b{display:block;font-size:22px}
section{border-top:1px solid var(--line);padding:14px 0}.head{display:flex;justify-content:space-between;gap:6px 16px;flex-wrap:wrap;margin-bottom:10px}
.cost{font-weight:600}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px}
.b{border:1.5px solid;border-radius:8px;padding:8px 10px;min-width:0;color:#1A201D}
.b h3{font-size:14px;margin:0 0 2px;display:flex;gap:6px}.b h3 i{font-style:normal;opacity:.6}
.b p{margin:2px 0;font-size:12px;overflow-wrap:anywhere}.st{font-weight:600}.b code{display:block;font:11px/1.45 ui-monospace,monospace;overflow-wrap:anywhere}
.b .nt{font-style:italic}.k{border:1.5px solid;border-radius:5px;padding:2px 8px;font-size:12px;color:#1A201D}
.done{background:#EAF3DE;border-color:#3B6D11}.now{background:#FAC775;border-color:#633806;border-width:3px}
.ready{background:#FAEEDA;border-color:#854F0B}.desk{background:#E6F1FB;border-color:#185FA5}
.blocked{background:#F1EFE8;border-color:#888780;border-style:dashed}.you{background:#FBEAF0;border-color:#993556}
.theirs{background:#EEEDFE;border-color:#534AB7}.later{background:transparent;border-color:#888780;border-style:dotted;color:var(--fg)}.opt{background:#fff;border-color:#B4B2A9;border-style:dotted}
@media(prefers-color-scheme:dark){:root{--bg:#111412;--fg:#DEE4E0;--f2:#A6B0AA;--line:#2A302C;--card:#181C19}}
</style></head><body><main>''',
'<h1>Phase 4, explain the control: everything that is left</h1>',
f'<p class="sub">22 Nov 2026. All {len(C)} lines of the handheld control, each in exactly one box. Work runs top to bottom; lanes 7 and 8 can be decided at any time. What is done is at the bottom.</p>',
'<div class="top">']
for v, w in ((f'{NOW} starts, ~{lo(hrs(NOW))} h', 'committed now: memory first'), (DONE, 'lines explained, or no start needed here'), (len(C) - DONE, 'lines still open'),
             (rng(*S), 'starts, whole phase'), (rng(*HR, lo) + ' h', 'console time, whole phase')):
    o.append(f'<div class="num"><b>{v}</b>{w}</div>')
o.append('</div><p class="sub">Not in the totals: splits of whatever moves, lane 6, lane 7, long sessions, voided starts. One start = 12.9 min, our measured median.</p><div class="key">')
o += [f'<span class="k {k}">{e(w)}</span>' for k, w in WORD.items()]
o.append('</div>')
for key, title, sub, bs in LANES[1:] + LANES[:1]:   # what's left first, what's done last
    n, s, h = T[key]
    c = ([f'{n} lines'] if n else []) + ([f'{rng(*s)} starts'] if s[1] else []) + ([f'~{rng(*h, lo)} h'] if h[1] else [])
    o.append(f'<section><div class="head"><div><h2>{key}. {e(title)}</h2><p class="sub">{e(sub)}</p></div><span class="cost">{" · ".join(c)}</span></div><div class="g">')
    for b in bs:
        o.append(f'<div class="b {b["s"]}"><h3><i>{b["i"]}</i>{e(b["t"])}</h3><p><span class="st">{e(WORD[b["s"]])}</span> · {e(b["take"])}</p>'
                 + ('<code>' + e(', '.join(short(x) for x in b['l'])) + '</code>' if len(b['l']) > 12 else ''.join(f'<code>{e(short(x))}</code>' for x in b['l']))
                 + (f'<p class="nt">{e(b["note"])}</p>' if b['note'] else '') + '</div>')
    o.append('</div></section>')
o.append('</main></body></html>')
(H.parent / 'PHASE4-LEFT.html').write_text('\n'.join(o))

m = [f'# Phase 4: all {len(C)} control lines, each in one box (22 Nov 2026)', '', 'Made by `phase4/build_map.py`; the map is `PHASE4-LEFT.html`.', '',
     '| box | state | line | ledger, 19 Nov | changes the store |', '|---|---|---|---|---|']
for *_, bs in LANES:
    for b in bs:
        for n in b['l']:
            r = R.get(n); st = (r and r['own_shader_store']) or n == 'EDEN_UP_CANONICAL_KEYS'
            m.append(f"| {b['i']} {b['t']} | {WORD[b['s']]} | `{n}` | {r['phase4'] if r else 'harness'} | {'yes' if st else ''} |")
(H.parent / 'PHASE4-LINES.md').write_text('\n'.join(m) + '\n')

print('control lines', len(C), '| boxes', sum(len(l[3]) for l in LANES))
for k, t, _, bs in LANES:
    n, s, h = T[k]; print(f'{k} {t:48} boxes {len(bs):2} lines {n:3} starts {rng(*s):8} hours {rng(*h, lo)}')
print('committed', NOW, 'starts', lo(hrs(NOW)), 'h')
print('total starts', rng(*S), 'hours', rng(*HR, lo), '| open lines', len(C) - DONE, '| store units', UNITS, 'stores', NS)
bad = [(n, b['i']) for k, _, _, bs in LANES if k in ('1', '2', '3', '4') for b in bs for n in b['l']
       if n in R and (R[n]['own_shader_store'] or n == 'EDEN_UP_CANONICAL_KEYS')]
print('store-changing lines in same-store lanes:', bad)
