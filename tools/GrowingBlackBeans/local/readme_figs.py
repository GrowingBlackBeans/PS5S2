"""Draw the README's two SVG figures from data, so they can be redrawn rather than hand-edited (10 Dec 2026).

    python3 -I tools/GrowingBlackBeans/local/readme_figs.py OUT_DIR

Writes OUT_DIR/frame-relay.svg (the frame relay on the alpha), OUT_DIR/roadmap.svg (phases 0-6 for outside readers:
each phase's goal and meaning, and its main items, from PHASES below) and OUT_DIR/phase4-lanes.svg (phase 4's lanes 0-9:
what each tested, and its lines, from LANES and LANE_LINES below), and OUT_DIR/phase6-coverage.svg (phase 6's
coverage map: what each box measures and its state, from COVERAGE below). Each figure is drawn on its own white card, so it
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


MONO = 'font-family="SFMono-Regular,Menlo,Consolas,monospace"'


def wrap(text, n):
    """Greedy word wrap to lines of at most n characters."""
    out, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = f'{cur} {w}' if cur else w
    return out + ([cur] if cur else [])


# The roadmap for outside readers (10 Dec 2026): each phase's goal and what it means, and its main items in plain
# words. Curated from the working roadmap; internal bookkeeping items are left out. state: done/partial/notyet
PHASES = [
    ('0', 'Secure what exists', 'done', 'Nothing can be lost to one command.',
     "The build branch, the alpha's source and the test recordings are backed up and can be restored.",
     [('Build branch rescued', 'done'), ("Alpha's source bundled, restored", 'done'), ('Recordings backed up', 'done')]),
    ('1', 'Read what we already have', 'done', 'Every earlier run scored.',
     'Before testing anything new, score every run already on file with one shared scorer, and publish what it covers.',
     [('One scorer for every run', 'done'), ('1,332 earlier runs scored', 'done'), ('Memory readers for the logs', 'done'),
      ('Coverage report published', 'done')]),
    ('2', 'Write the rules down', 'done', 'How to measure is written in the repo.',
     'How a run is set up, what it records, which numbers count, and in what order problems are taken.',
     [('Measuring rules', 'done'), ('Run contract: ten fixed numbers', 'done'), ('Order of priorities', 'done'),
      ('No game pictures in the repo', 'done')]),
    ('3', 'Make the control real', 'done', 'One stable, repeatable reference.',
     "The control is the unchanged alpha with its own settings file. Every test is a difference from it, so it has to repeat.",
     [('Source rebuilds identically', 'done'), ('Control on three firmwares', 'done'), ('Control runs packed, shared', 'done'),
      ('Scripted route arrives 5 of 5', 'done')]),
    ('4', 'Explain the control', 'partial', 'No setting in the control unexplained.',
     "The control's settings file has 172 lines. Each is tested on and off against the control, lane by lane (below), "
     'and gets a verdict.',
     [('Every line mapped to a lane', 'done'), ('Settings screened, bisected', 'done'), ('Memory batches A to D', 'done'),
      ('Same-store lines (lane 4)', 'done'), ('Weak verdicts re-tested (lane 7)', 'done'), ("Where a frame's time goes", 'done'),
      ('Memory wear in long play', 'done'), ('Base check on every result', 'done'), ('Own-store lines (lane 5)', 'partial'),
      ('Picture, movies, long play (6)', 'partial'), ('Docked, quiet lines off', 'partial'), ('Memory refusals: the fit', 'partial'),
      ('Verdicts written up', 'partial')]),
    ('5', 'Build the gate', 'partial', 'Every change judged by the same gate.',
     'Noise floors from identical control runs, a permutation test, and four stages: stable, picture, fast, smooth.',
     [('Noise floors, cold and warm', 'done'), ('The gate tool', 'done'), ('Warm starts start the same', 'done'),
      ('Memory at the wall measured', 'done'), ('Crashes and refusals scored', 'done'), ('The frame after a black screen', 'done'),
      ('Picture stage: flash counter', 'partial')]),
    ('6', 'Finish the regime', 'partial', 'Every part of the coverage map has a number.',
     'Frame time, hitches, memory, flashes, crashes, audio and input lag, each measured by a tool that repeats.',
     [('Architecture review', 'done'), ('Five scripted routes', 'partial'), ('Unattended starts', 'partial'),
      ('Hitch trace on the control', 'partial'), ('One flash counter', 'partial'), ('Living evaluation report', 'partial'),
      ('Measure-only instruments build', 'partial'), ('Capture in every start', 'notyet'), ('Audio dropouts', 'notyet'),
      ('Input lag', 'notyet')]),
]


def roadmap(as_of='10 Dec 2026'):
    W, x0, lw, gap = 1100, 20, 330, 16
    cx = x0 + lw + gap                      # where the item boxes start
    cols, cw, ch, cg = 3, 232, 28, 6       # item boxes: 3 a row
    rows_out, y = [], 100
    for no, title, st, goal, desc, items in PHASES:
        d = wrap(desc, 50)
        lh = 30 + 20 + len(d) * 17 + 14     # title, goal, description
        n = (len(items) + cols - 1) // cols
        ih = n * (ch + cg) - cg
        h = max(lh, ih)
        rows_out.append((no, title, st, goal, d, items, y, h))
        y += h + 14
    H = y + 6
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" {FONT}>',
         f'<rect width="{W}" height="{H}" rx="12" fill="#FFFFFF"/>',
         f'<text x="{x0}" y="34" font-size="20" font-weight="600" fill="{INK}">The roadmap, phases 0 to 6 ({esc(as_of)})</text>',
         f'<text x="{x0}" y="56" font-size="13" fill="{MUTE}">Each phase ends on a condition, not a date. On the left, the phase and '
         f'what it means; on the right, its main pieces of work.</text>',
         legend(x0, 82, [('done', 'done'), ('partial', 'in progress'), ('notyet', 'not started')])]
    for no, title, st, goal, d, items, y, h in rows_out:
        f, b, t = STATE[st]
        s.append(f'<rect x="{x0}" y="{y}" width="{lw}" height="{h}" rx="8" fill="{f}" stroke="{b}" stroke-width="1.5"/>')
        s.append(f'<text x="{x0 + 14}" y="{y + 24}" font-size="15" font-weight="600" fill="{t}">{no}. {esc(title)}</text>')
        s.append(f'<text x="{x0 + 14}" y="{y + 44}" font-size="13" font-style="italic" fill="{t}">{esc(goal)}</text>')
        for k, line in enumerate(d):
            s.append(f'<text x="{x0 + 14}" y="{y + 66 + k * 17}" font-size="12.5" fill="{t}">{esc(line)}</text>')
        for j, (it, ist) in enumerate(items):
            ix, iy = cx + (j % cols) * (cw + cg), y + (j // cols) * (ch + cg)
            f, b, t = STATE[ist]
            s.append(f'<rect x="{ix}" y="{iy}" width="{cw}" height="{ch}" rx="6" fill="{f}" stroke="{b}"/>')
            s.append(f'<text x="{ix + 10}" y="{iy + 18.5}" font-size="12.5" fill="{t}">{esc(it)}</text>')
    s.append('</svg>')
    return '\n'.join(s)


# Phase 4's lanes (10 Dec 2026): every line of the control's settings file, in the lane that tests it, with what the
# lane tested and found, in plain words. The lines are the map of 22 Nov (PHASE4-LINES.md); EDEN_VMA_BLOCK_MIB, mapped
# to lane 7, was also tested alone in lane 5. state: done/partial; MOVED marks a line whose test moved a number.
LANES = [
    ('0', 'Already explained', 'done',
     'Logging, diagnostic and test-harness lines, plus the guest-swap lines, which already had clear verdicts (turning '
     'the swapper off crashed 3 of 3 starts). Nothing left to run.'),
    ('1', 'Finish what was running', 'done',
     'Two memory-reclaim lines that were already being tested on the console when phase 4 began: finished and read.'),
    ('2', 'Desk work before console time', 'done',
     'Guards that never fire on the test route, or that act outside memory. Settled from the code and the logs, '
     'without console time.'),
    ('3', 'Memory batches A to D', 'done',
     'Holds at the big load, memory drains, reserves, scratch memory and wait timers, each taken out against the '
     'control. Most were quiet; the drain moved. Batch D\'s one lead did not repeat on the control.'),
    ('4', 'Everything else on the same shader store', 'done',
     'Driver cache, pipelines, texture cache, game-specific patches, thread placement and the JIT. Tested in mixes, '
     'then alone where a mix moved; each was quiet alone. Closed 2 Dec.'),
    ('5', 'Lines that need their own shader store', 'partial',
     "These lines are part of the shader store's name, so each needs a store of its own before it can be taken out. "
     'One at a time so far: four quiet, and lazy present moved (without it, memory runs tighter and the big load is '
     'about 10 s slower). Six more run 10 to 12 Dec. Three pointer lines are not yet tested; the upscale lines go with lane 6.'),
    ('6', 'Lines the field route cannot answer', 'partial',
     'Lines that change the picture, act only in movies, or act only after about 9 minutes of play, so they need other '
     'routes. The long-play line was quiet; the picture and movie lines are to be redone on the control.'),
    ('7', 'Weak verdicts: re-open or accept', 'done',
     'Lines whose earlier verdict rested on thin evidence: re-tested or accepted. The JIT set was split line by line; '
     'its page table is worth about 1 fps. Closed 2 Dec.'),
    ('8', 'Open questions on the roadmap', 'partial',
     'Questions that aren\'t one line. Memory after the field and memory wear in long play are answered; the park wait '
     'is to be redone on the control.'),
    ('9', 'Close the phase', 'partial',
     'All the quiet lines off together: handheld done, docked on 14 Dec. Then the memory-refusal fit (16 Dec), and '
     'the verdicts.'),
]
MOVED = {'EDEN_PS5_LAZY_PRESENT'}


def lanes():
    W, x0 = 1100, 20
    cols, cw, lh = 4, 262, 17                 # the lines: 4 a row, in a code font
    blocks, y = [], 104
    for no, title, st, summary in LANES:
        lines = LANE_LINES.get(no, [])
        d = wrap(summary, 150)
        h = 34 + len(d) * 17 + (10 + ((len(lines) + cols - 1) // cols) * lh if lines else 0) + 12
        blocks.append((no, title, st, d, lines, y, h))
        y += h + 10
    H = y + 10
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" {FONT}>',
         f'<rect width="{W}" height="{H}" rx="12" fill="#FFFFFF"/>',
         f'<text x="{x0}" y="34" font-size="20" font-weight="600" fill="{INK}">Phase 4: every line of the control\'s settings, by lane (10 Dec 2026)</text>',
         f'<text x="{x0}" y="56" font-size="13" fill="{MUTE}">The control\'s settings file has 172 lines. A lane groups the lines that '
         f'are tested the same way. Lanes 8 and 9 hold no lines of their own.</text>',
         legend(x0, 84, [('done', 'closed'), ('partial', 'in progress')]),
         f'<rect x="{x0 + 250}" y="{74}" width="14" height="14" rx="3" fill="#FFFFFF" stroke="{STATE["partial"][1]}" stroke-width="2"/>'
         f'<text x="{x0 + 270}" y="{85}" font-size="12" fill="{MUTE}">a line whose test moved a number</text>']
    for no, title, st, d, lines, y, h in blocks:
        f, b, t = STATE[st]
        s.append(f'<rect x="{x0}" y="{y}" width="{W - 2 * x0}" height="{h}" rx="8" fill="{f}" stroke="{b}" stroke-width="1.2"/>')
        cnt = f'{len(lines)} lines' if lines else 'no lines of its own'
        s.append(f'<text x="{x0 + 14}" y="{y + 24}" font-size="15" font-weight="600" fill="{t}">{no}. {esc(title)}'
                 f'<tspan font-size="12.5" font-weight="400" dx="10">{cnt}</tspan></text>')
        for k, line in enumerate(d):
            s.append(f'<text x="{x0 + 14}" y="{y + 44 + k * 17}" font-size="12.5" fill="{t}">{esc(line)}</text>')
        ly = y + 44 + len(d) * 17 + 6
        for j, name in enumerate(lines):
            lx, yy = x0 + 14 + (j % cols) * cw, ly + (j // cols) * lh
            if name in MOVED:
                s.append(f'<rect x="{lx - 4}" y="{yy - 12}" width="{len(name) * 6.4 + 8:.0f}" height="16" rx="3" fill="#FFFFFF" '
                         f'stroke="{STATE["partial"][1]}" stroke-width="2"/>')
            s.append(f'<text x="{lx}" y="{yy}" font-size="10.5" {MONO} fill="{t}">{esc(name)}</text>')
    s.append('</svg>')
    return '\n'.join(s)


LANE_LINES = {
    '0': [
        'EDEN_NX2_TC_LOG', 'EDEN_NX2_HANG_WATCH', 'RADV_PS5_MEMORY_REPORT',
        'EDEN_NX2_JUNK_TRACE', 'EDEN_NX2_RADV_STALL_DUMP', 'EDEN_GBB_FPS_5S',
        'EDEN_UP_OOT_FRAME_WAIT', 'EDEN_NX2_DMA_SNAPSHOT', 'EDEN_UP_BLIT_EDGE_CLAMP',
        'EDEN_UP_WIDE_COMPUTE_SSBOS', 'EDEN_UP_SHADER_PREP', 'RADV_PS5_SUBMIT_THREAD',
        'EDEN_NX2_GPU_TRANSCODE_MIB', 'EDEN_UP_HEAP_WAIT_MS', 'EDEN_UP_FRITCHII_USAGE_TRACKER',
        'EDEN_NX2_RADV_COPY_PROP_FREE', 'EDEN_UP_MEM_CENSUS', 'EDEN_PERF_REPORT',
        'EDEN_GPU_TIME', 'EDEN_NX2_SPLIT_WAITS', 'EDEN_UP_OOT_NATIVE_ZSTD',
        'EDEN_UP_SKIP_STALE_UPLOADS', 'EDEN_UP_AREA_VMA_SNAPSHOT', 'EDEN_UP_PRESSURE_DRAIN_COUNT',
        'EDEN_UP_BIG_IMAGE_LOG', 'EDEN_UP_PASSED_ACQUIRE_COUNT', 'EDEN_UP_GPU_READ_THROUGH',
        'EDEN_UP_FAULT_RESERVE', 'EDEN_UP_FAULT_LAST_TRY', 'EDEN_UP_GPU_READ_THROUGH_LOADS',
        'EDEN_UP_GPU_READ_THROUGH_LOADS_MIB', 'EDEN_UP_GPU_READ_THROUGH_LOADS_HOLD_MIB', 'EDEN_UP_GPU_READ_THROUGH_LOADS_WAIT_MS',
        'EDEN_UP_GPU_READ_THROUGH_LOADS_CLOSE_S', 'EDEN_TEST_DISCARD_SAVE', 'EDEN_TEST_BOOT',
        'EDEN_TEST_SCRIPT', 'EDEN_GUEST_SWAP', 'EDEN_UP_PACK_PRESSURE_MS',
        'EDEN_UP_PACK_PRESSURE_MIB', 'EDEN_UP_PACK_PRESSURE_COLD_S', 'EDEN_GUEST_SWAP_AHEAD_MIB',
        'EDEN_GUEST_SWAP_COLD_S',
    ],
    '1': [
        'EDEN_UP_PACK_ON_REFUSAL', 'EDEN_GUEST_SWAP_RECLAIM',
    ],
    '2': [
        'EDEN_UP_HEAP_RESCUE', 'RADV_PS5_INTERNAL_RESERVE_MIB', 'EDEN_UP_VK_OOM_RETRY',
        'EDEN_UP_GPU_BADALLOC_BACKSTOP', 'EDEN_JIT_RESERVE_LEND', 'EDEN_UP_JIT_LEND_UNDER_FLOOR',
        'EDEN_NX2_GRAPHICS_PIPELINE_OOM_RETRY', 'EDEN_UP_SHADER_SET_STREAM', 'EDEN_UP_SHADER_SET_INDEX',
        'EDEN_UP_SHADER_SET_PREPASS_WORKERS', 'EDEN_UP_SHADER_SET_COMPUTE', 'EDEN_UP_SHADER_SET_MESH',
        'EDEN_NX2_PIPELINE_FAIL_SOFT', 'EDEN_NX2_UPLOAD_CAP_MIB', 'EDEN_UP_CACHE_KEEP_GOOD',
        'EDEN_NX2_DEFER_WRITEBACK_OOM',
    ],
    '3': [
        'EDEN_UP_LOAD_HOLD', 'EDEN_UP_LOAD_HOLD_FREE_MIB', 'EDEN_UP_HEAP_HOLD_AT_LOAD',
        'EDEN_UP_HEAP_HOLD_REFILL_MIB', 'EDEN_UP_HEAP_HOLD_SPARE_MIB', 'EDEN_UP_PRESSURE_DRAIN',
        'EDEN_UP_PRESSURE_DRAIN_PENDING_MIB', 'EDEN_UP_DRAIN_AT_AREA', 'EDEN_GUEST_RESERVE_FLOOR',
        'EDEN_UP_RESERVE_TABLES', 'EDEN_UP_DMA_SCRATCH_MIB', 'EDEN_UP_TABLE_RESERVE',
        'EDEN_AREA_CHANGE_SCRATCH_RELEASE', 'EDEN_HEAP_KEEP_ARENAS', 'EDEN_MEMORY_REPORT_THREAD',
        'EDEN_UP_GUEST_WRITE_WAIT_MS', 'EDEN_UP_JIT_COMMIT_WAIT_MS', 'EDEN_UP_NEW_WAIT_MS',
        'EDEN_UP_BLOCK_WAIT_TRIM',
    ],
    '4': [
        'EDEN_UP_DRIVER_CACHE_EVERY', 'MESA_SHADER_CACHE_MAX_SIZE', 'RADV_PS5_DISK_CACHE_SKIP_KNOWN',
        'RADV_PS5_DISK_CACHE_PUT_NEW', 'RADV_PS5_DISK_CACHE_ZLIB_LEVEL', 'EDEN_UP_PREP_UNREAD_HANDLE',
        'EDEN_PIPELINE_MEMORY_GATE_MIB', 'EDEN_PIPELINE_MEMORY_GATE_MS', 'EDEN_PIPELINE_MEMORY_GATE_WORKERS',
        'EDEN_UP_SHADER_REMOVAL_REFRESH', 'EDEN_UP_KEEP_BOOT_PIPELINES', 'EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB',
        'EDEN_UP_FIRST_START_LIST_WRITE', 'EDEN_NX2_TRANSCODE_WAIT', 'EDEN_UP_AREA_BUDGET',
        'EDEN_UP_STALE_TARGETS', 'EDEN_UP_TC_SHORT_COLLECT', 'EDEN_UP_TC_OOM_SPARE_FRAMES',
        'EDEN_NX2_OOT_DYNAMIC_FPS', 'EDEN_UP_OOT_FAST_LOOKUP', 'EDEN_UP_OOT_POLL_BACKOFF',
        'EDEN_PS5_PIN', 'EDEN_PS5_PLACE', 'EDEN_UP_FRITCHII_WIDEAFF',
        'EDEN_JIT_DISPATCH_BITS', 'EDEN_NX2_RADV_MESH_COMPUTE_LATE_DEREFS', 'EDEN_NUP_CACHE_MIB',
        'EDEN_UP_IR_FREE_RUNTIME', 'EDEN_JIT_CACHE_MIB', 'RADV_PS5_DISK_CACHE_DRAIN_EXIT',
    ],
    '5': [
        'EDEN_GMMU_SPARSE', 'EDEN_PS5_LAZY_PRESENT', 'EDEN_NX2_TENSOR',
        'EDEN_NX2_TENSOR_ONLY', 'EDEN_NX2_TENSOR_BACKGROUND', 'EDEN_NX2_NET_BARRIER',
        'EDEN_NX2_TABLE_POOL_MIB', 'EDEN_NX2_PAIRED_POINTERS', 'EDEN_NX2_NATIVE_TABLES',
        'EDEN_NX2_FETCH_COUNT', 'EDEN_GBB_TRUST_COPY', 'EDEN_NX2_RESNAPSHOT',
        'EDEN_NX2_DOWNLOAD_GUARDS', 'EDEN_STREAM_RING_MIB', 'EDEN_UP_FRITCHII_GRHAND',
        'EDEN_NX2_TRANSCODE_KEEP_MIB', 'EDEN_NX2_TRANSCODE_THREADS', 'EDEN_TC_SCRATCH_KEEP_MIB',
        'EDEN_NX2_PIPELINE_WORKERS', 'EDEN_UP_SHADER_PREP_SOURCE_STAMP', 'EDEN_UP_CANONICAL_KEYS',
        'EDEN_NX2_UPSCALE_SAME_SIZE',
    ],
    '6': [
        'EDEN_NX2_OOT_MAX_RESOLUTION', 'EDEN_NX2_OOT_VISUAL_WORKAROUND', 'EDEN_NX2_RADV_MESH_COMPUTE',
        'EDEN_NX2_AV1_THREADS', 'EDEN_NX2_AV1_FRAME_DELAY', 'EDEN_KERNEL_RESOURCE_MIB',
    ],
    '7': [
        'EDEN_JIT_TABLE', 'EDEN_JIT_FCMP_ADC', 'EDEN_JIT_CHECKBIT_FLAGS',
        'EDEN_JIT_FREE_MOVES', 'EDEN_JIT_R13', 'EDEN_JIT_PAGE_REUSE',
        'EDEN_NX2_NO_UPLOAD_STORE', 'EDEN_NX2_CRAM_RESERVE_MIB', 'EDEN_VMA_BLOCK_MIB',
        'EDEN_UP_WAIT_RECLAIM', 'EDEN_NX2_BC_COLLECT_MIB', 'EDEN_NX2_TC_TEMP_BUFFER_FRAMES',
        'EDEN_NX2_TEX_TRIM_MIB', 'EDEN_NX2_AREA_EVICT', 'EDEN_NX2_TC_EXPECTED_MIB',
        'EDEN_NX2_TC_CRITICAL_MIB', 'EDEN_NX2_TC_KEEP_ASYNC', 'EDEN_NX2_RADV_MESH_COMPUTE_LONE',
        'EDEN_NX2_ZPASS_PAUSE', 'EDEN_GBB_NAN_GUARD', 'EDEN_GBB_POSITION_INVARIANT',
        'EDEN_NX2_MASK_UNWRITTEN', 'EDEN_UP_VDEC_BUSY', 'EDEN_UP_FS_NO_THROTTLE',
        'EDEN_UP_AM_THREADS', 'EDEN_UP_MOVIE_PACE', 'EDEN_UP_MOVIE_CLOCK',
        'EDEN_UP_NUP_LAZY_DECODE', 'EDEN_GBB_PIPELINE_SAVE_20S', 'EDEN_NX2_PRELOAD_ALL_PIPELINES',
        'EDEN_UP_IR_FREE', 'EDEN_NX2_UPSCALE_SQUARE', 'EDEN_NX2_COND_TRACE',
        'EDEN_NX2_QUERY_KEEP_PENDING',
    ],
}


# Phase 6's coverage map for outside readers (10 Dec 2026): what each box measures and where it stands, in plain words.
# Curated from the working map of 1 Dec, brought up to date (the architecture review, the measure-only build a186-gbb5).
COVERAGE = [
    ('What a frame costs, piece by piece',
     'Tools that split a frame\'s time and memory into its parts, so a fix can aim at the part that costs most.', [
        ('CPU time of each graphics thread', 'partial', 'In the measure-only build; not yet run.'),
        ('GPU time per kind of pass', 'partial', 'In the alpha, off in the control: turned on for one batch.'),
        ('What the graphics front waits for', 'partial', 'In the alpha, log only: about 12.5 ms a frame.'),
        ('The back\'s time by code region', 'partial', 'A sampler in the alpha; needs symbols to name regions.'),
        ('Memory maps on a clock', 'partial', 'In the measure-only build: pools and heap pages by fill.'),
        ('Upload bytes every 5 s', 'partial', 'In the measure-only build; not yet run.'),
        ('Who holds the memory pool', 'done', 'Read from 101 control runs: slack and GPU-written images.'),
        ('Memory packing against hitches', 'done', 'During the big load, nearly every slow window was unpacking.'),
        ('System calls and kernel locks', 'notyet', 'Hidden inside the core threads; needs a build.'),
        ('JIT compile cost per hitch', 'notyet', 'Would show whether compiling ahead could help.'),
     ]),
    ('Picture, sound and feel',
     'What a player notices beyond frame rate. Each needs a tool that gives the same number twice.', [
        ('Hitch trace on the control', 'partial', 'The alpha bins frame times; the rule for a hitch is fixed.'),
        ('One flash counter', 'partial', 'Two exist (in the emulator, and from a capture); pick one.'),
        ('Game speed', 'partial', 'The alpha can log it; not on in the control yet.'),
        ('Capture in every start', 'notyet', 'A full-rate video beside every scripted start.'),
        ('Audio dropouts', 'notyet', 'Dropouts a minute and time lost, from a capture with sound.'),
        ('Input lag', 'notyet', 'Milliseconds from a button press to the frame that shows it.'),
        ('Rendering checks', 'notyet', 'Missing or wrong objects at fixed camera points.'),
     ]),
    ('Unattended starts',
     'A small computer cabled to the console runs scripted starts on its own, so batches run overnight.', [
        ('Safety checklist', 'done', 'Written and approved before the first start.'),
        ('The runner, built and guarded', 'done', 'Stops itself on a wrong settings file or a fast start.'),
        ('Batches overnight', 'done', 'Every phase 4 batch since late November.'),
        ('Hand against runner', 'partial', 'The check that runner starts match hand starts, 4 and 4.'),
        ('Saved cache copies', 'partial', 'Each start restores the same caches from a checked copy.'),
     ]),
    ('Coverage still without a number',
     'Parts of the game and of play that no tool measures yet.', [
        ('Long sessions', 'partial', 'Hand play only: memory wears by about 190-490 MiB a session.'),
        ('Crashes per 100 starts, by kind', 'partial', 'Every start is sorted; a rate is not compiled yet.'),
        ('Later areas', 'partial', 'Routes exist; floors measured for one later area.'),
        ('Handheld or docked, per run', 'partial', 'Not yet recorded as a column for every run.'),
        ('Restart against reload', 'notyet', 'Memory after each, at the same point in the game.'),
        ('In-game time at each stop', 'notyet', 'Needs area markers in the log.'),
     ]),
    ('Reading it all',
     'Turning the numbers into a picture of what the emulator does, kept up to date.', [
        ('Architecture review', 'done', '14 parts of the design, 7 candidate changes, each with a test.'),
        ('Living evaluation report', 'partial', 'Every batch updates it; corrections are kept in the open.'),
     ]),
]


def coverage():
    W, x0, cols, gapx, gapy = 1100, 20, 3, 10, 10
    cw = (W - 2 * x0 - 28 - (cols - 1) * gapx) // cols
    blocks, y = [], 104
    for title, summary, items in COVERAGE:
        d = wrap(summary, 150)
        rows, ih = [], []
        for r in range(0, len(items), cols):
            row = [(t, st, wrap(desc, 50)) for t, st, desc in items[r:r + cols]]
            rows.append(row)
            ih.append(max(30 + len(w) * 16 for *_, w in row) + 6)
        h = 34 + len(d) * 17 + 8 + sum(ih) + gapy * (len(ih) - 1) + 14
        blocks.append((title, d, rows, ih, y, h))
        y += h + 10
    H = y + 10
    n = {k: sum(1 for *_, its in COVERAGE for it in its if it[1] == k) for k in ('done', 'partial', 'notyet')}
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" {FONT}>',
         f'<rect width="{W}" height="{H}" rx="12" fill="#FFFFFF"/>',
         f'<text x="{x0}" y="34" font-size="20" font-weight="600" fill="{INK}">Phase 6: the coverage map, box by box (10 Dec 2026)</text>',
         f'<text x="{x0}" y="56" font-size="13" fill="{MUTE}">Phase 6 ends when every box has a number from a tool that repeats. '
         f'{n["done"]} done, {n["partial"]} in progress, {n["notyet"]} not started.</text>',
         legend(x0, 84, [('done', 'has a number'), ('partial', 'in progress'), ('notyet', 'not started')])]
    for title, d, rows, ih, y, h in blocks:
        s.append(f'<rect x="{x0}" y="{y}" width="{W - 2 * x0}" height="{h}" rx="8" fill="#FAFAF7" stroke="#B4B2A9"/>')
        s.append(f'<text x="{x0 + 14}" y="{y + 24}" font-size="15" font-weight="600" fill="{INK}">{esc(title)}</text>')
        for k, line in enumerate(d):
            s.append(f'<text x="{x0 + 14}" y="{y + 44 + k * 17}" font-size="12.5" fill="{MUTE}">{esc(line)}</text>')
        yy = y + 44 + len(d) * 17
        for row, rh in zip(rows, ih):
            for j, (t, st, w) in enumerate(row):
                f, b, tc = STATE[st]
                bx = x0 + 14 + j * (cw + gapx)
                dash = ' stroke-dasharray="4 3"' if st == 'notyet' else ''
                s.append(f'<rect x="{bx}" y="{yy}" width="{cw}" height="{rh}" rx="6" fill="{f}" stroke="{b}"{dash}/>')
                s.append(f'<text x="{bx + 10}" y="{yy + 19}" font-size="13" font-weight="600" fill="{tc}">{esc(t)}</text>')
                for k, line in enumerate(w):
                    s.append(f'<text x="{bx + 10}" y="{yy + 37 + k * 16}" font-size="12" fill="{tc}">{esc(line)}</text>')
            yy += rh + gapy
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
    out = pathlib.Path(sys.argv[-1]); out.mkdir(parents=True, exist_ok=True)
    (out / 'roadmap.svg').write_text(roadmap())
    (out / 'phase4-lanes.svg').write_text(lanes())
    (out / 'frame-relay.svg').write_text(relay())
    (out / 'phase6-coverage.svg').write_text(coverage())
    print('wrote', out / 'roadmap.svg', out / 'phase4-lanes.svg', out / 'frame-relay.svg')
