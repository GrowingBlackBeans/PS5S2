"""Draw the README's two SVG figures from data, so they can be redrawn rather than hand-edited (10 Dec 2026).

    python3 -I tools/GrowingBlackBeans/local/readme_figs.py ROADMAP_JSON OUT_DIR

Writes OUT_DIR/frame-relay.svg (the frame relay on the alpha), OUT_DIR/roadmap.svg (phases 0-6, every item a box coloured by its state, from roadmap.json) and
OUT_DIR/phase4-lanes.svg (phase 4's lanes 0-9, from LANES below). Each figure is drawn on its own white card, so it
reads the same in GitHub's light and dark themes. Standard library only. Nothing here comes from any game's picture.
"""
import html, json, pathlib, sys

STATE = {  # fill, border, text
    'done': ('#EAF3DE', '#3B6D11', '#27500A'),
    'partial': ('#FAEEDA', '#854F0B', '#633806'),
    'notyet': ('#F1EFE8', '#888780', '#444441'),
    'offbase': ('#FAECE7', '#993C1D', '#712B13'),
}
INK, MUTE, FONT = '#1A201D', '#5F5E5A', 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'
esc = lambda s: html.escape(str(s), quote=True)


def clip(s, n):
    return s if len(s) <= n else s[:n - 1] + '…'


def legend(x, y, items):
    out = []
    for k, label in items:
        f, b, _ = STATE[k]
        dash = ' stroke-dasharray="4 3"' if k == 'offbase' else ''
        out.append(f'<rect x="{x}" y="{y - 10}" width="14" height="14" rx="3" fill="{f}" stroke="{b}"{dash}/>'
                   f'<text x="{x + 20}" y="{y + 1}" font-size="12" fill="{MUTE}">{esc(label)}</text>')
        x += 30 + 7 * len(label)
    return ''.join(out)


def roadmap(d):
    phases = d['phases']
    colw, gap, x0, y0, ih = 192, 10, 20, 96, 22
    rows = max(len(p['items']) for p in phases)
    W = x0 * 2 + len(phases) * colw + (len(phases) - 1) * gap
    H = y0 + 64 + rows * (ih + 4) + 24
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" {FONT}>',
         f'<rect width="{W}" height="{H}" rx="12" fill="#FFFFFF"/>',
         f'<text x="{x0}" y="34" font-size="20" font-weight="600" fill="{INK}">The roadmap, phases 0 to 6 (as of {esc(d["as_of"])})</text>',
         f'<text x="{x0}" y="56" font-size="13" fill="{MUTE}">Each phase ends on a condition, not a date. Every box is one item; its colour is its state.</text>',
         legend(x0, 80, [('done', 'done'), ('partial', 'part done or in review'), ('notyet', 'not started')])]
    for i, p in enumerate(phases):
        x = x0 + i * (colw + gap)
        f, b, t = STATE[p['state'] if p['state'] in STATE else 'notyet']
        n = {k: sum(1 for it in p['items'] if it['state'] == k) for k in ('done', 'partial', 'notyet')}
        s.append(f'<rect x="{x}" y="{y0}" width="{colw}" height="56" rx="8" fill="{f}" stroke="{b}" stroke-width="1.5"/>')
        s.append(f'<text x="{x + 10}" y="{y0 + 20}" font-size="13" font-weight="600" fill="{t}">{p["no"]}. {esc(clip(p["title"], 25))}</text>')
        s.append(f'<text x="{x + 10}" y="{y0 + 37}" font-size="11" fill="{t}">{esc(clip(p["goal"], 33))}</text>')
        s.append(f'<text x="{x + 10}" y="{y0 + 51}" font-size="11" fill="{t}">{n["done"]} done · {n["partial"]} part · {n["notyet"]} not yet</text>')
        for j, it in enumerate(p['items']):
            y = y0 + 64 + j * (ih + 4)
            f, b, t = STATE[it['state'] if it['state'] in STATE else 'notyet']
            w = 2.2 if it.get('moved') else 1
            s.append(f'<rect x="{x}" y="{y}" width="{colw}" height="{ih}" rx="5" fill="{f}" stroke="{b}" stroke-width="{w}">'
                     f'<title>{esc(it["title"])}: {esc(it.get("note", ""))}</title></rect>')
            s.append(f'<text x="{x + 8}" y="{y + 15}" font-size="11" fill="{t}">{esc(clip(it["title"], 32))}</text>')
    s.append('</svg>')
    return '\n'.join(s)


# Phase 4's lanes, 10 Dec 2026 (the dossier's phase 4 map of 5 Dec, brought up to date). state: done/partial/notyet/offbase
LANES = [
    ('0', 'Already explained', 43, 'done', 'no starts needed'),
    ('1', 'Finish what was running', 2, 'done', ''),
    ('2', 'Desk work before console time', 16, 'done', ''),
    ('3', 'Memory batches A to D', 19, 'done', 'B, C, CR read; D not repeated on the control (DG)'),
    ('4', 'Everything else, same store', 30, 'done', 'mixes, singles, partners read; closed 2 Dec'),
    ('5', 'Lines that need their own shader store', 22, 'partial', 'L5S line by line: m1-m4 quiet, m5 moved; m6, r1-r5 10-12 Dec; 5p, 5v to run on the control'),
    ('6', 'Lines the field route cannot answer', 6, 'partial', '6c quiet (ours); 6a, 6b ran off the control base: to redo'),
    ('7', 'Weak verdicts: re-open or accept', 34, 'done', 'the JIT set split (L7W); closed 2 Dec'),
    ('8', 'Open questions on the roadmap', None, 'partial', 'memory after the field, wear in play answered; park wait to redo on the control'),
    ('9', 'Close the phase', None, 'partial', 'all quiet lines off (9B) read; docked split 9CF 14 Dec; refusal fit 16 Dec; verdicts'),
]


def lanes():
    W, x0, y0, rh = 1100, 20, 104, 40
    H = y0 + len(LANES) * (rh + 6) + 20
    total = sum(n for *_, n, _, _ in [(l[0], l[1], l[2], l[3], l[4]) for l in LANES] if n)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" {FONT}>',
         f'<rect width="{W}" height="{H}" rx="12" fill="#FFFFFF"/>',
         f'<text x="{x0}" y="34" font-size="20" font-weight="600" fill="{INK}">Phase 4: every line of the control, by lane (10 Dec 2026)</text>',
         f'<text x="{x0}" y="56" font-size="13" fill="{MUTE}">The control\'s settings file has 172 lines. Each lane groups lines that are tested the same way; '
         f'{total} lines sit in lanes 0-7.</text>',
         legend(x0, 84, [('done', 'closed'), ('partial', 'in progress'), ('offbase', 'part ran off the control base')])]
    for i, (no, title, n, st, note) in enumerate(LANES):
        y = y0 + i * (rh + 6)
        f, b, t = STATE[st]
        s.append(f'<rect x="{x0}" y="{y}" width="{W - 2 * x0}" height="{rh}" rx="7" fill="{f}" stroke="{b}"/>')
        s.append(f'<text x="{x0 + 12}" y="{y + 25}" font-size="15" font-weight="600" fill="{t}">{esc(no)}</text>')
        s.append(f'<text x="{x0 + 40}" y="{y + 25}" font-size="14" font-weight="600" fill="{t}">{esc(title)}</text>')
        if n:
            s.append(f'<text x="{x0 + 360}" y="{y + 25}" font-size="13" fill="{t}">{n} lines</text>')
        s.append(f'<text x="{x0 + 440}" y="{y + 25}" font-size="12" fill="{t}">{esc(clip(note, 95))}</text>')
        if no in ('6', '8'):
            s.append(f'<rect x="{W - x0 - 18}" y="{y + 12}" width="12" height="12" rx="2" fill="{STATE["offbase"][0]}" '
                     f'stroke="{STATE["offbase"][1]}" stroke-dasharray="4 3"/>')
    s.append('</svg>')
    return '\n'.join(s)


# The frame relay on the alpha (EVALUATION/CURRENT.md, corpus read of 4 Dec 2026: 484 field-route runs, ms a frame)
STAGES = [
    ("The game's CPU", 'runs the game', '~11 ms', '~16 ms', 'notyet'),
    ('Graphics thread, front', 'reads commands, waits on the back', '~19 ms waiting', 'not measured', 'notyet'),
    ('Graphics thread, back', 'turns them into Vulkan work', '~30 ms busy', '~37 ms busy', 'partial'),
    ("The PS5's GPU", 'draws the frame', '~30 ms busy', '~41 ms busy', 'offbase'),
]
FRAMES = [('Field walk', 54, 'partial'), ('After the load', 71, 'offbase')]


def relay():
    W, x0, bw, bh, ag = 1100, 20, 236, 118, 36
    y0 = 92
    H = 430
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" {FONT}>',
         f'<rect width="{W}" height="{H}" rx="12" fill="#FFFFFF"/>',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTE}"/></marker></defs>',
         f'<text x="{x0}" y="34" font-size="20" font-weight="600" fill="{INK}">Where a frame goes: a relay (the alpha, Ocarina of Time)</text>',
         f'<text x="{x0}" y="56" font-size="13" fill="{MUTE}">Each stage mostly waits for the one before it; none is saturated. '
         f'Field walk, then after the load. Corpus read of 4 Dec: 484 runs.</text>',
         legend(x0, 80, [('notyet', 'within the budget'), ('partial', 'the back: the main cost'), ('offbase', 'over the budget after the load')])]
    for i, (name, role, walk, after, st) in enumerate(STAGES):
        x = x0 + i * (bw + ag)
        f, b, tc = STATE[st]
        s.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="8" fill="{f}" stroke="{b}" stroke-width="1.5"/>')
        s.append(f'<text x="{x + 12}" y="{y0 + 24}" font-size="14" font-weight="600" fill="{tc}">{esc(name)}</text>')
        s.append(f'<text x="{x + 12}" y="{y0 + 44}" font-size="12" fill="{tc}">{esc(role)}</text>')
        s.append(f'<text x="{x + 12}" y="{y0 + 76}" font-size="12" fill="{tc}">walk</text>'
                 f'<text x="{x + bw - 12}" y="{y0 + 76}" font-size="13" font-weight="600" fill="{tc}" text-anchor="end">{esc(walk)}</text>')
        s.append(f'<text x="{x + 12}" y="{y0 + 98}" font-size="12" fill="{tc}">after the load</text>'
                 f'<text x="{x + bw - 12}" y="{y0 + 98}" font-size="13" font-weight="600" fill="{tc}" text-anchor="end">{esc(after)}</text>')
        if i < len(STAGES) - 1:
            s.append(f'<line x1="{x + bw + 4}" y1="{y0 + bh / 2}" x2="{x + bw + ag - 4}" y2="{y0 + bh / 2}" stroke="{MUTE}" stroke-width="2" marker-end="url(#ah)"/>')
    last = x0 + (len(STAGES) - 1) * (bw + ag) + bw / 2
    yb = y0 + bh
    s.append(f'<path d="M{last},{yb + 4} V{yb + 26} H{x0 + bw / 2} V{yb + 8}" fill="none" stroke="{MUTE}" stroke-width="1.5" '
             f'stroke-dasharray="5 4" marker-end="url(#ah)"/>')
    s.append(f'<text x="{(last + x0 + bw / 2) / 2}" y="{yb + 42}" font-size="12" fill="{MUTE}" text-anchor="middle">the next frame waits for this one</text>')
    # frame time against the budget
    gy, lx, gx, gw, scale = 300, x0, x0 + 150, W - 2 * x0 - 190, 80.0
    s.append(f'<text x="{lx}" y="{gy - 18}" font-size="14" font-weight="600" fill="{INK}">The whole frame, against the 30 fps budget</text>')
    for j, (label, ms, st) in enumerate(FRAMES):
        y = gy + j * 40
        f, b, tc = STATE[st]
        w = gw * ms / scale
        s.append(f'<text x="{lx}" y="{y + 19}" font-size="13" fill="{INK}">{esc(label)}</text>')
        s.append(f'<rect x="{gx}" y="{y}" width="{w:.1f}" height="28" rx="5" fill="{f}" stroke="{b}"/>')
        s.append(f'<text x="{gx + w + 8:.1f}" y="{y + 19}" font-size="13" font-weight="600" fill="{tc}">{ms} ms ({1000 / ms:.1f} fps)</text>')
    bx = gx + gw * 33.3 / scale
    s.append(f'<line x1="{bx:.1f}" y1="{gy - 8}" x2="{bx:.1f}" y2="{gy + 76}" stroke="{STATE["done"][1]}" stroke-width="2" stroke-dasharray="6 4"/>')
    s.append(f'<text x="{bx + 6:.1f}" y="{gy + 98}" font-size="12" fill="{STATE["done"][2]}">33.3 ms: 30 fps</text>')
    s.append('</svg>')
    return '\n'.join(s)


if __name__ == '__main__':
    d = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    (out / 'roadmap.svg').write_text(roadmap(d))
    (out / 'phase4-lanes.svg').write_text(lanes())
    (out / 'frame-relay.svg').write_text(relay())
    print('wrote', out / 'roadmap.svg', out / 'phase4-lanes.svg', out / 'frame-relay.svg')
