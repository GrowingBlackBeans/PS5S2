"""Batches A, AS, B, C, L7, CR, L6 and L4 (M1B-F-REDRAFT.md; L7 = lane 7's re-opened lines, 25 Nov; CR = C's w repeated, L6 = lane 6c, 26 Nov): write, check, read.
    python3 -I batch_kit.py make  <PKG> A <out dir>          write the 24 start folders, then check them
    python3 -I batch_kit.py check <PKG> A <dir>              before the first start: every folder, every declaration
    python3 -I batch_kit.py read  <PKG> A <dir> <stk dir>    after: the rules, against this batch's own controls
    python3 -I batch_kit.py start <PKG> A <dir> <n> <stk dir>  one start as it comes back: boot, settings, numbers
    python3 -I batch_kit.py aa    <PKG> <stk dir> RUN...     how often the rules call a move between identical controls
The split is agreed (Vampinity, D2 discussioncomment-19813133). `make` needs the batch's frozen rules, BATCH-<b>-RULES.md
beside this file: their hash goes in every header, and `check` and `read` refuse a batch whose rules changed since."""
import os, sys, re, json, hashlib, itertools, pathlib, shutil, statistics as st

BATCH = {
 'A': {'x': ('load hold', ['EDEN_UP_LOAD_HOLD', 'EDEN_UP_LOAD_HOLD_FREE_MIB'], r'^EDEN_UP_LOAD_HOLD: #'),
       'y': ('heap hold at load', ['EDEN_UP_HEAP_HOLD_AT_LOAD', 'EDEN_UP_HEAP_HOLD_REFILL_MIB', 'EDEN_UP_HEAP_HOLD_SPARE_MIB'], r'^EDEN_UP_HEAP_HOLD \d+ s:'),
       'z': ('drain', ['EDEN_UP_PRESSURE_DRAIN', 'EDEN_UP_PRESSURE_DRAIN_PENDING_MIB', 'EDEN_UP_DRAIN_AT_AREA'], r'^EDEN_UP_(PRESSURE_DRAIN \d|DRAIN_AT_AREA drain)')},
 'AS': {'w': ('drain at area', ['EDEN_UP_DRAIN_AT_AREA'], r'^EDEN_UP_DRAIN_AT_AREA drain')},
 'B': {'x': ('reserve floor', ['EDEN_GUEST_RESERVE_FLOOR'], r'reserve (?:[0-9]|[12][0-9]|3[0-2]) blocks \(floor '),
       'y': ('reserved tables', ['EDEN_UP_RESERVE_TABLES'], r'^EDEN_UP_RESERVE_TABLES'),
       'z': ('DMA scratch', ['EDEN_UP_DMA_SCRATCH_MIB'], r'^EDEN_UP_DMA_SCRATCH_MIB:')},
 # batch C (Vampinity's, taken over by us 25 Nov): the memory lines with a thin count line or none
 'C': {'w': ('table reserve', ['EDEN_UP_TABLE_RESERVE'], r'^EDEN_UP_TABLE_RESERVE on:'),
       'x': ('scratch release at an area change', ['EDEN_AREA_CHANGE_SCRATCH_RELEASE'], None),
       'y': ('keep arenas', ['EDEN_HEAP_KEEP_ARENAS'], None),
       'z': ('memory report thread', ['EDEN_MEMORY_REPORT_THREAD'], None)},
 # batch C's w repeated alone (BATCH-CR-RULES.md, 26 Nov): the same arm, proof and count line as C's w
 'CR': {'w': ('table reserve', ['EDEN_UP_TABLE_RESERVE'], r'^EDEN_UP_TABLE_RESERVE on:')},
 # lane 6c alone (BATCH-L6-RULES.md, 26 Nov): no line of its own on the field route
 'L6': {'w': ('kernel resource cap', ['EDEN_KERNEL_RESOURCE_MIB'], None)},
 # lane 7's re-opened lines (sessions/2026-11-25/findings/LANE7-DECISIONS.md). A proof of None: the unit prints nothing
 # of its own, so its best quiet verdict is "no harm seen". 'E:' = the line is in eden_log.txt, not stderr.
 'L7': {'w': ('the JIT set', ['EDEN_JIT_TABLE', 'EDEN_JIT_FCMP_ADC', 'EDEN_JIT_CHECKBIT_FLAGS', 'EDEN_JIT_FREE_MOVES', 'EDEN_JIT_R13', 'EDEN_JIT_PAGE_REUSE'], None),
        'x': ('preload all pipelines', ['EDEN_NX2_PRELOAD_ALL_PIPELINES'], None),
        'y': ('code-memory reserve 256', ['EDEN_NX2_CRAM_RESERVE_MIB'], r'reserve \d+ blocks \(floor 32, target 128\)'),
        'z': ('IR free at boot builds', ['EDEN_UP_IR_FREE'], None)},  # L7 amendment 1: the lines are IR_FREE_RUNTIME's
 # L4 = lane 4's first mix (29 Nov): six groups of up to four units, one per family, and v alone (BATCH-L4-RULES.md)
 'L4': {'p': ('group p', ['EDEN_UP_PREP_UNREAD_HANDLE', 'EDEN_UP_DRIVER_CACHE_EVERY', 'EDEN_UP_AREA_BUDGET', 'EDEN_UP_OOT_FAST_LOOKUP'], None),
        'q': ('group q', ['EDEN_PIPELINE_MEMORY_GATE_MIB', 'EDEN_PIPELINE_MEMORY_GATE_MS', 'EDEN_PIPELINE_MEMORY_GATE_WORKERS',
                          'MESA_SHADER_CACHE_MAX_SIZE', 'EDEN_UP_STALE_TARGETS', 'EDEN_UP_OOT_POLL_BACKOFF'], None),
        'r': ('group r', ['EDEN_UP_SHADER_REMOVAL_REFRESH', 'RADV_PS5_DISK_CACHE_SKIP_KNOWN', 'EDEN_UP_TC_SHORT_COLLECT', 'EDEN_PS5_PIN', 'EDEN_PS5_PLACE'], None),
        's': ('group s', ['EDEN_UP_KEEP_BOOT_PIPELINES', 'EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB', 'RADV_PS5_DISK_CACHE_PUT_NEW',
                          'EDEN_UP_TC_OOM_SPARE_FRAMES', 'EDEN_JIT_DISPATCH_BITS'], None),
        't': ('group t', ['EDEN_UP_FIRST_START_LIST_WRITE', 'RADV_PS5_DISK_CACHE_ZLIB_LEVEL', 'EDEN_UP_FRITCHII_WIDEAFF'], None),
        'u': ('group u', ['EDEN_UP_IR_FREE_RUNTIME', 'EDEN_JIT_CACHE_MIB', 'EDEN_NX2_RADV_MESH_COMPUTE_LATE_DEREFS', 'RADV_PS5_DISK_CACHE_DRAIN_EXIT'], None),
        'v': ('unpacked-file cache 32 MiB', ['EDEN_NUP_CACHE_MIB'], None)},
 # L4B = lane 4's second mix (30 Nov): every p-u unit with new partners, one per family; two new units alone (BATCH-L4B-RULES.md)
 'L4B': {'a': ('group a', ['EDEN_PIPELINE_MEMORY_GATE_MIB', 'EDEN_PIPELINE_MEMORY_GATE_MS', 'EDEN_PIPELINE_MEMORY_GATE_WORKERS',
                           'RADV_PS5_DISK_CACHE_ZLIB_LEVEL', 'EDEN_NX2_RADV_MESH_COMPUTE_LATE_DEREFS', 'EDEN_UP_AREA_BUDGET'], None),
         'b': ('group b', ['EDEN_PS5_PIN', 'EDEN_PS5_PLACE', 'EDEN_UP_PREP_UNREAD_HANDLE', 'RADV_PS5_DISK_CACHE_DRAIN_EXIT', 'EDEN_UP_OOT_POLL_BACKOFF'], None),
         'd': ('group d', ['EDEN_JIT_DISPATCH_BITS', 'EDEN_UP_FIRST_START_LIST_WRITE', 'EDEN_UP_DRIVER_CACHE_EVERY', 'EDEN_UP_TC_SHORT_COLLECT'], None),
         'e': ('group e', ['EDEN_UP_TC_OOM_SPARE_FRAMES', 'EDEN_UP_IR_FREE_RUNTIME', 'MESA_SHADER_CACHE_MAX_SIZE', 'EDEN_UP_FRITCHII_WIDEAFF'], None),
         'f': ('group f', ['EDEN_UP_KEEP_BOOT_PIPELINES', 'EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB', 'RADV_PS5_DISK_CACHE_SKIP_KNOWN',
                           'EDEN_UP_OOT_FAST_LOOKUP', 'EDEN_JIT_CACHE_MIB'], None),
         'g': ('group g', ['EDEN_UP_SHADER_REMOVAL_REFRESH', 'RADV_PS5_DISK_CACHE_PUT_NEW', 'EDEN_UP_STALE_TARGETS'], None),
         'h': ('dynamic fps', ['EDEN_NX2_OOT_DYNAMIC_FPS'], 'E:Ocarina of Time: Dynamic FPS on'),
         'j': ('transcode wait', ['EDEN_NX2_TRANSCODE_WAIT'], None)},
 # L4S = lane 4's singles (30 Nov): eight of the nine units that moved in both mixes, each alone (BATCH-L4S-RULES.md)
 'L4S': {'a': ('thread placement', ['EDEN_PS5_PIN', 'EDEN_PS5_PLACE'], None),
         'b': ('poll backoff', ['EDEN_UP_OOT_POLL_BACKOFF'], None),
         'd': ('JIT dispatch bits', ['EDEN_JIT_DISPATCH_BITS'], None),
         'e': ('short collect', ['EDEN_UP_TC_SHORT_COLLECT'], None),
         'f': ('out-of-memory spare', ['EDEN_UP_TC_OOM_SPARE_FRAMES'], None),
         'g': ('driver cache max size', ['MESA_SHADER_CACHE_MAX_SIZE'], None),
         'j': ('disk cache put new', ['RADV_PS5_DISK_CACHE_PUT_NEW'], None),
         'k': ('stale targets', ['EDEN_UP_STALE_TARGETS'], r'E:EDEN_UP_STALE_TARGETS: \d+ stale render targets deleted')},
 # L7W = L7's w split (1 Dec): the JIT set's six lines, each alone (BATCH-L7W-RULES.md)
 # I1 = three log-only instruments, each ADDED alone (1 Dec; BATCH-I1-RULES.md): lines in ADD, none removed
 'I1': {'p': ('core-pair probe', [], None), 'l': ('list-wait stats', [], None), 's': ('frame shape and game speed', [], None)},
 # L4P = lane 4's partners (1 Dec): the six units the singles left as suspects, each alone (BATCH-L4P-RULES.md)
 'L4P': {'a': ('memory gate', ['EDEN_PIPELINE_MEMORY_GATE_MIB', 'EDEN_PIPELINE_MEMORY_GATE_MS', 'EDEN_PIPELINE_MEMORY_GATE_WORKERS'], r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under'),
         'b': ('keep boot pipelines', ['EDEN_UP_KEEP_BOOT_PIPELINES', 'EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB'], r'H:^EDEN_ENV EDEN_UP_KEEP_BOOT_PIPELINES='),
         'd': ('first-start list write', ['EDEN_UP_FIRST_START_LIST_WRITE'], r'E:EDEN_UP_FIRST_START_LIST_WRITE: on'),
         'e': ('driver cache every', ['EDEN_UP_DRIVER_CACHE_EVERY'], r'E:EDEN_UP_DRIVER_CACHE_EVERY=\d+: the driver pipeline cache is written every'),
         'f': ('IR free in play', ['EDEN_UP_IR_FREE_RUNTIME'], r'E:EDEN_UP_IR_FREE: .*\(GPU thread\).*freed before its driver compile'),
         'g': ('wide affinity', ['EDEN_UP_FRITCHII_WIDEAFF'], r'E:EDEN_UP_FRITCHII_WIDEAFF: thread')},
 'L7W': {'a': ('direct page table', ['EDEN_JIT_TABLE'], None),
         'b': ('float compare and carry', ['EDEN_JIT_FCMP_ADC'], None),
         'd': ('check-bit flags', ['EDEN_JIT_CHECKBIT_FLAGS'], None),
         'e': ('free moves', ['EDEN_JIT_FREE_MOVES'], None),
         'f': ('r13 allocated', ['EDEN_JIT_R13'], None),
         'g': ('page reuse', ['EDEN_JIT_PAGE_REUSE'], None)},
 # DG = batch D's G confirmed on our console from the clean seed (1 Dec; BATCH-DG-RULES.md). Its count line: the fault waits
 'DG': {'g': ('guest write wait', ['EDEN_UP_GUEST_WRITE_WAIT_MS'], r'^EDEN_UP_FAULT_WAIT end')}}
# what taking each unit out leaves (read in T186's source, 22 Nov)
OFF = {
 'A': {'x': ['off value: LOAD_HOLD unset = no hold. LOAD_HOLD_FREE_MIB unset = 2200/512, the same value, read by the hold alone.',
             'also gone with it: the images, swap, heap trim and drain the hold asks for, and its refill of the heap spare.'],
       'y': ['off value: HEAP_HOLD_AT_LOAD unset = no hold and no spare. SPARE_MIB and REFILL_MIB are read only when it is on.'],
       'z': ['off value: PRESSURE_DRAIN unset = count only (PRESSURE_DRAIN_COUNT stays on); PENDING_MIB unset = 64, used for counting only.',
             'also gone with it: drain at area (it runs only inside pressure drain) and the drain step of load hold (the same test).',
             'so this arm is all three. If it moves, the only member that can come out alone is drain at area.']},
 'AS': {'w': ['off value: DRAIN_AT_AREA unset = no drain at an area change and no window of eager drains.',
             'pressure drain and load hold\'s drain step stay on: this is batch A\'s z with only its one separable member out.']},
 'B': {'x': ['off value: RESERVE_FLOOR unset = 128 blocks, which is the target (CRAM_RESERVE_MIB=256): nothing is above the floor.',
             'reported as "reserve floor out: shedding off, with the caches\' short-memory signal" (they call memory short below 128 MiB held).',
             'screened with it: JIT_RESERVE_LEND, which can then lend nothing. JIT_LEND_UNDER_FLOOR stays on, down to 16 blocks.'],
       'y': ['off value: RESERVE_TABLES unset = 0, nothing reserved: six texture tables and the buffer table (15.2 MiB) grow by doubling.',
             'best verdict "no harm seen": 4 starts miss the risky growth about 1 time in 5.'],
       'z': ['off value: DMA_SCRATCH_MIB unset = 0: four engines\' read and write scratch, 11 MiB each, 88 MiB in all, not reserved.',
             'each grows to the largest copy instead; a copy that can\'t grow goes through in stripes (0920, always on).']},
 'C': {'w': ['off value: TABLE_RESERVE unset = 0 blocks: the sparse tables have no reserve of their own, filled before every other.',
             'a table that finds no block then takes from the guest reserve like any write (and waits up to 10 s, then the session ends).'],
       'x': ['off value: AREA_CHANGE_SCRATCH_RELEASE unset = a scratch buffer growing destructively keeps its old buffer until the new one',
             'is allocated, so both are held at once for a moment (scratch_buffer.h). No line of its own: best quiet verdict "no harm seen".'],
       'y': ['off value: KEEP_ARENAS unset = empty heap arenas are given back instead of staying with their thread records.',
             'no on-line; the heap lines report idle arenas and given_back per start. Not harm-only: T51 (1 run each) had 878 MiB',
             'largest block without it against 623 with it.'],
       'z': ['off value: MEMORY_REPORT_THREAD unset = the low-memory burst report and the heap trim run on the GPU thread again.',
             'no line of its own: best quiet verdict "no harm seen".']},
 'L6': {'w': ['off value: KERNEL_RESOURCE_MIB unset = the title\'s kernel resource keeps its full size (about 47 MiB), backed and zeroed at boot:',
              'about 39 MiB more real memory held from the first second. No line of its own on this route: best quiet verdict "no harm seen".']},
 'CR': {'w': ['off value: TABLE_RESERVE unset = 0 blocks: the sparse tables have no reserve of their own, filled before every other.',
              'a table that finds no block then takes from the guest reserve like any write (and waits up to 10 s, then the session ends).',
              'batch C\'s w repeated: more room at the black in C (p 0.0011), here against fresh controls.']},
 'L7': {'w': ['off value: the six JIT lines unset = the plain JIT paths (table dispatch, compare-and-carry, flag checks, free moves, r13, page reuse).',
              'one arm for the set; it is split only if it moves. No boot line of its own: best quiet verdict "no harm seen".'],
        'x': ['off value: PRELOAD_ALL_PIPELINES unset = the boot builds only the pipelines the used list names; the rest when first needed.',
              'the shader store is kept (scheduling only). The boot may then read a Total Pipeline Count under 4: counted all the same.'],
        'y': ['off value: CRAM_RESERVE_MIB unset = the guest reserve targets 256 blocks (512 MiB) instead of 128 (256 MiB).',
              'the floor stays 32 blocks. Its own line: "reserve N blocks (floor 32, target 256)".'],
        'z': ['off value: IR_FREE unset = a boot-time build keeps its translated IR until the driver compile returns.',
              'IR_FREE_RUNTIME (lane 4j) stays on: it reads its own switch and acts on builds made during play.']},
 'L4': {'p': ['off: a kept shader that never read a texture handle is thrown out for it; the driver cache is written as the driver decides;',
              'the area-change cleanup no longer deletes about what the burst brought in; the game name compares go byte by byte.'],
        'q': ['off: builds no longer take turns below 1024 MiB free; the driver disk cache cap is its default, not 8G;',
              'render targets drawn over and idle 10 frames stay; the game resource thread no longer sleeps after an empty check.'],
        'r': ['off: stages are not looked up again after programs are freed; the disk cache compresses writes it already holds;',
              'idle images under the 1024 MiB floor stay when the pool is short; the threads keep the system placement (no PIN, no PLACE).'],
        's': ['off: boot pipelines may be evicted before first use; the disk cache takes objects that are not new;',
              'the out-of-memory cleanup spares images of the last 3600 frames, not 60; the JIT lookup table is full size (about 90 MiB more).'],
        't': ['off: the used-pipeline list is not written; the disk cache compresses at its default level, not 1; the game threads keep their own core masks.'],
        'u': ['off: builds in play keep their IR until the driver compile returns; JIT caches are their built size, not 256/192/192 MiB;',
              'no late lowering of indirect reads for mesh-as-compute; no drain of the disk cache queue at exit.'],
        'v': ['off: the cache of unpacked game files is capped at 512 MiB instead of 32 (about 480 MiB more heap at most).']},
 'L4B': {'a': ['off: builds no longer take turns below 1024 MiB free; the disk cache compresses at its default level, not 1;',
               'the driver no longer lowers indirect reads late for mesh-as-compute; the area-change cleanup no longer deletes about what the burst brought in.'],
         'b': ['off: the threads keep the system placement (no PIN, no PLACE); a kept shader that never read a texture handle is thrown out for it;',
               'no drain of the disk cache queue at exit; the game resource thread no longer sleeps after an empty check.'],
         'd': ['off: the JIT lookup table is full size (about 90 MiB more); the used-pipeline list is not written;',
               'the driver cache is written as the driver decides; idle images under the 1024 MiB floor stay when the pool is short.'],
         'e': ['off: the out-of-memory cleanup spares images of the last 3600 frames, not 60; builds in play keep their IR until the driver compile returns;',
               'the driver disk cache cap is its default, not 8G; the game threads keep their own core masks.'],
         'f': ['off: boot pipelines may be evicted before first use; the disk cache compresses writes it already holds;',
               'the game name compares go byte by byte; JIT caches are their built size, not 256/192/192 MiB.'],
         'g': ['off: stages are not looked up again after programs are freed; the disk cache takes objects that are not new;',
               'render targets drawn over and idle 10 frames stay.'],
         'h': ['off: the game keeps its own fixed frame step, not the measured-time routine. The boot no longer prints "Dynamic FPS on".'],
         'j': ['off: with memory just refused, an ASTC decode starts anyway instead of waiting for the next use of its image. The store is kept (source stamp skip).']},
 'L4S': {'a': ['off: the threads keep the system placement (no PIN, no PLACE).'],
         'b': ['off: the game resource thread no longer sleeps after an empty check.'],
         'd': ['off: the JIT lookup table is full size (about 16 MiB a core, about 90 MiB more).'],
         'e': ['off: idle images under the collector 1024 MiB floor stay when the pool is short.'],
         'f': ['off: the out-of-memory cleanup spares images used in the last 3600 frames, not 60.'],
         'g': ['off: the driver disk cache cap is its default, not 8G.'],
         'j': ['off: the disk cache takes objects that are not new.'],
         'k': ['off: render targets drawn over and idle 10 frames stay. Its line, EDEN_UP_STALE_TARGETS: N stale render targets deleted, no longer prints.']},
 'I1': {'p': ['on: EDEN_UP_CPU_PAIR_PROBE=1, log only: CPU round trips once at start, to heap.log.'],
        'l': ['on: EDEN_UP_LISTWAIT_STATS=1, log only: where the front waits for chip-written lists, every 10 s.'],
        's': ['on: EDEN_UP_GPU_PASS_TIME=1, log only (misnamed): frame-time bins, the game speed, the load census.']},
 'L4P': {'a': ['off: builds no longer take turns under 1024 MiB free (on this route 1 build waited 2-4 ms a start).'],
         'b': ['off: pipelines the boot built may be evicted before a draw has used them.'],
         'd': ['off: the used-pipeline list is not kept or written. Its line no longer prints.'],
         'e': ['off: the driver pipeline cache is written when the driver decides, not every 1024 new pipelines in play.'],
         'f': ['off: builds during play keep their IR until the driver compile returns. The 6 GPU-thread IR free lines no longer print.'],
         'g': ['off: the game threads keep their own core masks. The 13 WIDEAFF lines no longer print.']},
 'L7W': {'a': ['off: the JIT keeps the packed page table (loads and stores decode each entry). Page reuse needs the direct table, so it stops acting too.'],
         'b': ['off: float compares take the plain code path, not compare-and-carry.'],
         'd': ['off: check-bit instructions take the plain flag code.'],
         'e': ['off: the register allocator makes no free moves.'],
         'f': ['off: r13 is not given to the register allocator.'],
         'g': ['off: nearby accesses each do their own page lookup (the direct table stays on).']},
 'DG': {'g': ['off: a guest write that needs a memory block waits 2 s for one (the unset default), not 10 s.',
              'Its line, EDEN_UP_GUEST_WRITE_WAIT_MS=10000: a guest write waits that long, no longer prints in heap.log.']}}
# one line each start prints when the unit is on: says which env really ran
MARK = {'A': {'x': r'^EDEN_UP_LOAD_HOLD on:', 'y': r'^EDEN_UP_HEAP_HOLD_AT_LOAD the heap', 'z': r'^EDEN_UP_PRESSURE_DRAIN mode 1:'},
        'AS': {'w': r'^EDEN_UP_DRAIN_AT_AREA on:'},
        'B': {'x': r'^EDEN_UP_JIT_LEND_UNDER_FLOOR mode 2: a code cache piece.*\(floor 32\)', 'y': r'^EDEN_UP_RESERVE_TABLES', 'z': r'^EDEN_UP_DMA_SCRATCH_MIB:'},
        'C': {'w': r'^EDEN_UP_TABLE_RESERVE on:', 'x': None, 'y': None, 'z': None},
        'CR': {'w': r'^EDEN_UP_TABLE_RESERVE on:'},
        'L6': {'w': None},
        'L7': {'w': None, 'x': None, 'y': r'reserve \d+ blocks \(floor 32, target 128\)', 'z': None},
        'L4': dict.fromkeys('pqrstuv'),
        'L4B': {**dict.fromkeys('abdefgj'), 'h': 'E:Ocarina of Time: Dynamic FPS on'},
        'L4S': {**dict.fromkeys('abdefgj'), 'k': r'E:EDEN_UP_STALE_TARGETS: \d+ stale render targets deleted'},
        'I1': {'p': r'H:^EDEN_UP_CPU_PAIR_PROBE cpus=', 'l': r'E:EDEN_UP_LISTWAIT_STATS reader in', 's': r'E:nx2:vi2 last 600 presents shape:'},
        'L4P': {'a': r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under', 'b': r'H:^EDEN_ENV EDEN_UP_KEEP_BOOT_PIPELINES=',
                'd': r'E:EDEN_UP_FIRST_START_LIST_WRITE: on', 'e': r'E:EDEN_UP_DRIVER_CACHE_EVERY=\d+: the driver pipeline cache is written every',
                'f': r'E:EDEN_UP_IR_FREE: .*\(GPU thread\).*freed before its driver compile', 'g': r'E:EDEN_UP_FRITCHII_WIDEAFF: thread'},
        'L7W': {'a': r'H:^EDEN_JIT_TABLE direct=1', 'b': r'H:^EDEN_JIT_CODEGEN .*fcmp_adc=1', 'd': r'H:^EDEN_JIT_CODEGEN .*checkbit_flags=1',
                'e': r'H:^EDEN_JIT_CODEGEN free_moves=1', 'f': r'H:^EDEN_JIT_CODEGEN .*r13=1', 'g': r'H:^EDEN_JIT_CODEGEN .*page_reuse=1'},   # L7W amendment 1
        'DG': {'g': r'H:^EDEN_UP_GUEST_WRITE_WAIT_MS=10000: a guest write waits that long'}}
# a line the arm's own start must show (the unit is not just missing, it ran with its off value)
ARM_MARK = {('B', 'x'): r'^EDEN_UP_JIT_LEND_UNDER_FLOOR mode 2: a code cache piece.*\(floor 128\)',
            ('L7', 'y'): r'reserve \d+ blocks \(floor 32, target 256\)',
            ('L7W', 'a'): r'H:^EDEN_JIT_TABLE direct=0', ('L7W', 'b'): r'H:^EDEN_JIT_CODEGEN .*fcmp_adc=0', ('L7W', 'd'): r'H:^EDEN_JIT_CODEGEN .*checkbit_flags=0',
            ('L7W', 'e'): r'H:^EDEN_JIT_CODEGEN free_moves=0', ('L7W', 'f'): r'H:^EDEN_JIT_CODEGEN .*r13=0', ('L7W', 'g'): r'H:^EDEN_JIT_CODEGEN .*page_reuse=0'}
# arms whose boot may read a Total Pipeline Count other than 4 and still count as warm (the store must still be reused)
TPC_FREE = {('L7', 'x')}
# 27 Nov (L7 amendment 2, CR the same): a control whose only fault is the close (the log cut while the app shuts
# down, after the read's window of script_done + 10 s) counts, when it ran under the whole-cache restore: the next
# start's caches come from the copy, not from this close, so the clean close protects nothing. Cut copies of good
# controls score the same on every read figure (sessions/2026-11-27/findings/CLOSE-CUTS.md).
CUT_CLOSE_OK = {'L7', 'CR', 'L4', 'L4B', 'L4S', 'L7W', 'I1', 'L4P', 'DG'}   # L4: built into its rules (29 Nov)
# 1 Dec (I1): lines an arm ADDS to the control. For these batches a unit's MARK must show in its own arm only.
ADD = {'I1': {'p': ['EDEN_UP_CPU_PAIR_PROBE=1'], 'l': ['EDEN_UP_LISTWAIT_STATS=1'], 's': ['EDEN_UP_GPU_PASS_TIME=1']}}
def added(b, a): return ADD.get(b, {}).get(a, []) if a != 'C' else []
# 1 Dec (DG): lines added to EVERY start of a batch, controls and arms alike, each with the line that proves it ran
BASE = {'DG': {'EDEN_UP_FAULT_LOG=1': r'^EDEN_UP_GPU_READ on: .*\bfault_log=1\b'}}
def ctl(P, b): return control(P) + list(BASE.get(b, {}))
# 1 Dec (DG): batches that start from another copy than ws2, and the boot that copy must give for a start to count
SEED = {'DG': dict(copy='cs1', known=80770, tpc=0, driver=False,
                   text='store prep_5093ab9e reused, 80770 known, 0 left to prepare, Total Pipeline Count 0, no driver pipeline cache loaded')}
# the best quiet verdict an arm can reach: 'count' = no change seen only if the proof counts don't overlap the controls'
CAP = {('B', 'x'): 'count', ('B', 'y'): 'no harm', ('L7', 'w'): 'no harm', ('L6', 'w'): 'no harm', ('L7', 'x'): 'no harm', ('L7', 'z'): 'no harm',
       ('C', 'x'): 'no harm', ('C', 'y'): 'no harm', ('C', 'z'): 'no harm', **{('L4', a): 'no harm' for a in 'pqrstuv'}, **{('L4B', a): 'no harm' for a in 'abdefghj'}, **{('L4S', a): 'no harm' for a in 'abdefgj'}, **{('L7W', a): 'no harm' for a in 'abdefg'}, ('DG', 'g'): 'no harm', ('L4P', 'b'): 'no harm', **{('I1', a): 'no harm' for a in 'pls'}}
# reported per arm, not tested (BATCH-B-RULES.md)
REPORT = {'B': {'x': [('reserve at or under 32 blocks', r'reserve (?:[0-9]|[12][0-9]|3[0-2]) blocks \(floor ')],
                'y': [('table refusals', r'^EDEN_UP_TABLE_REFUSED')],
                'z': [('DMA stripes', r'^EDEN_UP_DMA_STRIPE'), ('GPU bad_alloc caught', r'^EDEN_UP_GPU_BADALLOC')]},
          'C': {'w': [('table waits', r'(?i)table.{0,40}wait(ed|s) '), ('table refusals', r'^EDEN_UP_TABLE_REFUSED')],
                'y': [('arenas given back, at its last growth line', r'LAST:^EDEN_HEAP_GROWTH .*given_back=(\d+)'), ('idle-arena page lines', r'^EDEN_HEAP_PAGES .*idle arenas')]},
          'L6': {'w': [('the cap ran out', r'E:EDEN_KERNEL_RESOURCE all \d+ MiB of the pages are in use'), ('title resource in use', r'E:EDEN_KERNEL_RESOURCE \d+ MiB of 8 MiB')]},
          'CR': {'w': [('table waits', r'(?i)table.{0,40}wait(ed|s) '), ('table refusals', r'^EDEN_UP_TABLE_REFUSED')]},
          'L7': {'x': [('pipelines left for first use', r'E:cached graphics pipelines are built when first needed')],
                 'y': [('reserve at or under 32 blocks', r'reserve (?:[0-9]|[12][0-9]|3[0-2]) blocks \(floor ')],
                 'z': [('play builds freed (IR_FREE_RUNTIME, on in every arm)', r'E:EDEN_UP_IR_FREE: .*freed before its driver compile'), ('builder IR lines', r'E:EDEN_UP_IR_FREE: .*\(builder\)')]},
          'L4P': {'a': [('gate: builds waited (last report)', r'E:EDEN_PIPELINE_MEMORY_GATE: [1-9]\d* of \d+ builds waited')],
                  'e': [('driver cache writes', r'E:EDEN_UP_DRIVER_CACHE: wrote [1-9]')],
                  'f': [('play builds freed', r'E:EDEN_UP_IR_FREE: .*\(GPU thread\).*freed before its driver compile')]}}

# the proof line may still show this often in the arm (a guest fault takes a reserve block whatever the floor)
ALLOW = {}
RULES_FILE = {}   # a batch whose rules file is shared (L5S1-6: BATCH-L5S-RULES.md)
ORDER = 'C x C y C z C z C y C x C x C y C z C z C y C x'.split()
ORDERS = {'A': ORDER, 'B': ORDER, 'AS': 'C w C C w C C w C C w C'.split(), 'CR': 'C w C C w C C w C C w C'.split(), 'L6': 'C w C C w C C w C C w C'.split(),
          'L7': 'C w x C y z C C z y C x w C C x w C z y C C y z C w x C'.split(),
          'C': 'C w x C y z C C z y C x w C C x w C z y C C y z C w x C'.split(),
          'L4': ('C p q C r s t C u v ' 'C v u C t s r C q p ' 'C p q C r s t C u v ' 'C v u C t s r C q p').split(),
          'L4B': ('C a b C d e f C g h j ' 'C j h g C f e d C b a ' 'C a b C d e f C g h j ' 'C j h g C f e d C b a').split(),
          'L4S': ('C a b C d e f C g j k ' 'C k j g C f e d C b a ' 'C a b C d e f C g j k ' 'C k j g C f e d C b a').split(),
          'L7W': ('C a b C d e C f g ' 'C g f C e d C b a ' 'C a b C d e C f g ' 'C g f C e d C b a').split(),
          'L4P': ('C a b C d e C f g ' 'C g f C e d C b a ' 'C a b C d e C f g ' 'C g f C e d C b a').split(),
          'I1': 'C p l s C s l p C C p l s C s l p C'.split(),
          'DG': 'C g C C C C g C C C C g g C C C'.split()}
MINC = {'A': 10, 'B': 10, 'AS': 7, 'L7': 10, 'C': 10, 'CR': 7, 'L6': 7, 'L4': 10, 'L4B': 10, 'L4S': 10, 'L7W': 10, 'I1': 5, 'L4P': 10, 'DG': 10}   # eligible controls a read needs

# 9B = every same-store quiet line off together (n) and TRUST_COPY alone (t), 3 Dec (BATCH-9B-RULES.md, sha1 1a66dcba746a;
# amendment 1, the balanced order). One block here so no earlier batch's tables change.
NINEB = ["EDEN_UP_LOAD_HOLD", "EDEN_UP_LOAD_HOLD_FREE_MIB", "EDEN_UP_HEAP_HOLD_AT_LOAD", "EDEN_UP_HEAP_HOLD_REFILL_MIB", "EDEN_UP_HEAP_HOLD_SPARE_MIB", "EDEN_GUEST_RESERVE_FLOOR", "EDEN_UP_RESERVE_TABLES", "EDEN_UP_DMA_SCRATCH_MIB", "EDEN_AREA_CHANGE_SCRATCH_RELEASE", "EDEN_HEAP_KEEP_ARENAS", "EDEN_MEMORY_REPORT_THREAD", "EDEN_NX2_PRELOAD_ALL_PIPELINES", "EDEN_UP_IR_FREE", "EDEN_JIT_FCMP_ADC", "EDEN_JIT_CHECKBIT_FLAGS", "EDEN_JIT_R13", "EDEN_JIT_PAGE_REUSE", "EDEN_UP_OOT_POLL_BACKOFF", "EDEN_UP_TC_SHORT_COLLECT", "EDEN_UP_TC_OOM_SPARE_FRAMES", "MESA_SHADER_CACHE_MAX_SIZE", "RADV_PS5_DISK_CACHE_PUT_NEW", "EDEN_PIPELINE_MEMORY_GATE_MIB", "EDEN_PIPELINE_MEMORY_GATE_MS", "EDEN_PIPELINE_MEMORY_GATE_WORKERS", "EDEN_UP_KEEP_BOOT_PIPELINES", "EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB", "EDEN_UP_FIRST_START_LIST_WRITE", "EDEN_UP_DRIVER_CACHE_EVERY", "EDEN_UP_IR_FREE_RUNTIME", "EDEN_UP_FRITCHII_WIDEAFF", "RADV_PS5_DISK_CACHE_ZLIB_LEVEL", "EDEN_UP_AREA_BUDGET", "EDEN_UP_OOT_FAST_LOOKUP", "EDEN_NX2_RADV_MESH_COMPUTE_LATE_DEREFS", "EDEN_JIT_CACHE_MIB", "EDEN_NX2_TRANSCODE_WAIT", "EDEN_KERNEL_RESOURCE_MIB"]
BATCH['9B'] = {'n': ('every quiet line', NINEB, r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under'),
               't': ('trust copy', ['EDEN_GBB_TRUST_COPY'], r'H:^EDEN_ENV EDEN_GBB_TRUST_COPY=')}
OFF['9B'] = {'n': ['off: the 38 lines phase 4 called quiet, each unset (its own default), all at once: load hold, heap hold at load,',
                   'reserve floor, reserved tables, DMA scratch, scratch release, keep arenas, report thread, preload all, IR free (boot',
                   'and play), four JIT lines, the memory gate, keep boot, list write, driver cache every and max size, put new, zlib',
                   'level, poll backoff, short collect, OOM spare, area budget, fast lookup, late derefs, JIT cache, transcode wait, wide',
                   'affinity, kernel resource cap. With the reserve floor out JIT_RESERVE_LEND lends nothing; with load hold out its drain',
                   'step goes too (pressure drain stays on). A test, not a removal: nothing changes in the play settings.'],
             't': ['off: TRUST_COPY unset = a command entry on pages no GPU work wrote is read again from memory at a resume (after a',
                   'semaphore wait or a suspension) instead of from the words copied at submit. No line of its own: best verdict "no harm seen".']}
MARK['9B'] = {'n': r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under', 't': r'H:^EDEN_ENV EDEN_GBB_TRUST_COPY='}
CAP[('9B', 't')] = 'no harm'
REPORT['9B'] = {'n': [('list-write line', r'E:EDEN_UP_FIRST_START_LIST_WRITE: on'),
                      ('every-1,024 line', r'E:EDEN_UP_DRIVER_CACHE_EVERY=\d+: the driver pipeline cache is written every'),
                      ('play builds freed', r'E:EDEN_UP_IR_FREE: .*\(GPU thread\).*freed before its driver compile'),
                      ('wide affinity thread lines', r'E:EDEN_UP_FRITCHII_WIDEAFF: thread'),
                      ('GPU bad_alloc caught', r'^EDEN_UP_GPU_BADALLOC')],
                't': [('GPU bad_alloc caught', r'^EDEN_UP_GPU_BADALLOC')]}
ORDERS['9B'] = 'C n t C C t n C C t n C C n t C'.split()   # amendment 1 (the rules' order had unequal mean places)
ORDERS['DG'] = ORDERS['DG'] + ['C', 'C', 'C']   # DG amendment 3 (4 Dec): the three crashed controls rerun as starts 17-19
MINC['9B'] = 7
CUT_CLOSE_OK.add('9B')
def sizes(b): o = ORDERS[b]; return len(o), o.count('C'), len(o) - o.count('C')
SCRIPT, SHA = 'field-to-past-field.txt', 'c4fada64155f'
NUMS = {'refusals': 'graphics refusals', 'black': 'at the black MiB', 'u16': 's under 16 MiB',
        'worst': 'worst after the black ms', 'load': 'load s', 'walk': 'field walk fps'}
P_MOVE = 0.01
# 5 Dec (9B's read, #80): a seventh number. The six miss a stall that repeats every window after the load (worst after
# the black is the load's one long frame; the walk is read before it). Tested only in batches whose frozen rules name
# it (SEVEN); every other batch prints it as reported, not tested, so earlier calls don't change.
NUMS7 = {'awin': 'after-black window worst'}
SEVEN = set()
LABELS = {**NUMS, **NUMS7}

# RT = the memory report thread alone, a confirm of 9B's after-the-black stall (Vampinity, review of #80), 5 Dec
# (BATCH-RT-RULES.md, sha1 94587af6c674). The first batch tested on the seventh number. One block, as 9B's.
BATCH['RT'] = {'z': ('memory report thread', ['EDEN_MEMORY_REPORT_THREAD'], r'H:^EDEN_ENV EDEN_MEMORY_REPORT_THREAD=')}
OFF['RT'] = {'z': ['off: MEMORY_REPORT_THREAD unset = the low-memory burst report and the heap trim run on the GPU thread again',
                   '(performance.cpp:933). Confirms 9B\'s after-the-black stall (#80) or not. A test, not a removal: the line stays on.']}
MARK['RT'] = {'z': r'H:^EDEN_ENV EDEN_MEMORY_REPORT_THREAD='}
REPORT['RT'] = {'z': []}
ORDERS['RT'] = 'C z C C z C C z C C z C'.split()
MINC['RT'] = 7
CUT_CLOSE_OK.add('RT')
SEVEN.add('RT')

# L5 = lane 5's store mixes (agreed on D7, 3 Dec; p dropped 6 Dec, amendment 1), 5 Dec (BATCH-L5-RULES.md). Every arm takes out lines in the
# shader store's name, so each arm boots its OWN store (built before the batch: set starts, then a proof start); the
# controls boot ws2. STORE_ARM names an arm's store copy; its expected boot is read from L5-STORES.json, which the
# proof starts fill (automation/batch-l5/proof.py) before the rules freeze. One block, as 9B's and RT's.
L5 = {'m': ('memory mix', ['EDEN_STREAM_RING_MIB', 'EDEN_TC_SCRATCH_KEEP_MIB', 'EDEN_NX2_TRANSCODE_KEEP_MIB', 'EDEN_GMMU_SPARSE', 'EDEN_PS5_LAZY_PRESENT', 'EDEN_VMA_BLOCK_MIB']),
      # p (pointers mix: table pool, paired pointers, native tables) dropped 6 Dec, amendment 1: both its proof starts
      # lost the minimap arrow on the field walk (steer_timeout line=57) while the game ran at 18-19 fps.
      'r': ('runtime mix', ['EDEN_NX2_RESNAPSHOT', 'EDEN_NX2_DOWNLOAD_GUARDS', 'EDEN_UP_FRITCHII_GRHAND', 'EDEN_NX2_TRANSCODE_THREADS', 'EDEN_NX2_PIPELINE_WORKERS']),
      # s (amendment 2, 6 Dec): the store control. No line out: the control env on its own store, built at the title the
      # same way as m's and r's. Its store has ws2's name; its boot (own 1, TPC 1) and its copy l5-s tell it apart.
      's': ('store control', [])}
STORE_CONTROL = {('L5', 's')}   # the arms of a batch are called against this, not against the controls
MINS = {'L5': 6}   # store-control starts needed for that call: 4 v 6 floors at 1/210 = 0.005; 4 v 5 (0.008) is too near 0.01 with ties
BATCH['L5'] = {a: (name, rm, rf'H:^EDEN_ENV {rm[0]}=' if rm else None) for a, (name, rm) in L5.items()}
OFF['L5'] = {'m': ['off: the memory mix, each line unset (its own default): stream ring 64, scratch keep 16, transcode keep 32, sparse GPU',
                   'page table, lazy present, VMA block 8. ON ITS OWN STORE l5-m. A test, not a removal: nothing changes in the play settings.'],
             'r': ['off: the runtime mix, each line unset (its own default): resnapshot 0, download guards 0, GR hand, transcode threads 2,',
                   'pipeline workers 2. ON ITS OWN STORE l5-r. A test, not a removal: nothing changes in the play settings.'],
             's': ['store control: the control env unchanged, ON ITS OWN STORE l5-s, built at the title as m\'s and r\'s were.',
                   'Against the controls it reads the store\'s build; m and r are called against it (amendment 2).']}
MARK['L5'] = {a: rf'H:^EDEN_ENV {rm[0]}=' if rm else None for a, (name, rm) in L5.items()}
REPORT['L5'] = {a: [] for a in L5}
ORDERS['L5'] = list('CsCmCrCsCrCsCsCmsCrCmCsCmCsCsCrC')   # amendment 2 (6 Dec): 32 starts, C, m, r and s all at mean place 16.5
MINC['L5'] = 13
CUT_CLOSE_OK.add('L5')
SEVEN.add('L5')
STORE_ARM = {('L5', a): f'l5-{a}' for a in L5}
STORE_BOOT = ('shader_store', 'store_state', 'pipelines_known', 'left_to_prepare', 'own_records', 'total_pipeline_count')
def store_boots(b):
    """{arm: expected boot} from L5-STORES.json (the proof starts'); an arm without one has no expected boot yet.
    L5S sittings (7 Dec): a and b from L5S-STORES.json (keyed by single, m1 ... r5), s from L5-STORES.json (l5-s)."""
    here = pathlib.Path(__file__).parent
    if b in L5S_SITTINGS:
        f, g = here / 'L5S-STORES.json', here / 'L5-STORES.json'
        singles = json.loads(f.read_text()) if f.exists() else {}
        out = {a: singles[k] for a, k in zip(L5S_ARMS, L5S_SITTINGS[b]) if k in singles}
        if g.exists() and 's' in (l5 := json.loads(g.read_text())): out['s'] = l5['s']
        return out
    f = here / f'{b}-STORES.json'
    return json.loads(f.read_text()) if f.exists() else {}

# L5S = lane 5's moved mixes split line by line (7 Dec, BATCH-L5S-RULES.md, one rules file for six sittings). Each
# sitting is a pair of singles a and b (sitting 6: a alone), each the control minus ONE line on its own title-built store
# l5s-<key>, and the store control s on l5-s again; a and b are called against s, as L5's m and r were.
L5S_LINES = {'m1': 'EDEN_STREAM_RING_MIB', 'm2': 'EDEN_TC_SCRATCH_KEEP_MIB', 'm3': 'EDEN_NX2_TRANSCODE_KEEP_MIB',
             'm4': 'EDEN_GMMU_SPARSE', 'm5': 'EDEN_PS5_LAZY_PRESENT', 'm6': 'EDEN_VMA_BLOCK_MIB',
             'r1': 'EDEN_NX2_RESNAPSHOT', 'r2': 'EDEN_NX2_DOWNLOAD_GUARDS', 'r3': 'EDEN_UP_FRITCHII_GRHAND',
             'r4': 'EDEN_NX2_TRANSCODE_THREADS', 'r5': 'EDEN_NX2_PIPELINE_WORKERS'}
L5S_SITTINGS = {'L5S1': ('m1', 'm2'), 'L5S2': ('m3', 'm4'), 'L5S3': ('m5', 'm6'),
                'L5S4': ('r1', 'r2'), 'L5S5': ('r3', 'r4'), 'L5S6': ('r5',)}
# L5S amendment 1 (9 Dec, BATCH-L5S-AMENDMENT-1.md): if m5's store is proved in time, sitting 2 takes three singles
# (m3, m4, m5; the third is d, since c would read as a control) and the rest regroup into pairs: five sittings, not six.
# In force only once the amendment file exists (freeze.py L5S2 --amendment 1 --go writes it); L5S_A1=draft previews it
# for freeze.py's checks. Singles, stores, numbers and calls don't change; only the grouping, and so the order.
L5S_A1 = pathlib.Path(__file__).parent / 'BATCH-L5S-AMENDMENT-1.md'
if L5S_A1.exists() or os.environ.get('L5S_A1') == 'draft':
    L5S_SITTINGS = {'L5S1': ('m1', 'm2'), 'L5S2': ('m3', 'm4', 'm5'), 'L5S3': ('m6', 'r1'),
                    'L5S4': ('r2', 'r3'), 'L5S5': ('r4', 'r5')}
# L5S amendment 2 (10 Dec, BATCH-L5S-AMENDMENT-2.md, on top of amendment 1): the six singles left go in two sittings of
# three, each in sitting 2's 36-start order: sitting 3 m6, r1, r2; sitting 4 r3, r4, r5. Sittings 1 and 2 as run. In force
# only once the amendment file exists (freeze.py L5S3 --amendment 2 --go writes it); L5S_A2=draft previews it.
L5S_A2 = pathlib.Path(__file__).parent / 'BATCH-L5S-AMENDMENT-2.md'
if L5S_A2.exists() or os.environ.get('L5S_A2') == 'draft':
    L5S_SITTINGS = {'L5S1': ('m1', 'm2'), 'L5S2': ('m3', 'm4', 'm5'), 'L5S3': ('m6', 'r1', 'r2'), 'L5S4': ('r3', 'r4', 'r5')}
L5S_ARMS = 'abd'
L5S_ORDER3 = list('CsCaCbCdsCsCbaCdsC' + 'CsCaCbCdsCsCbaCdsC'[::-1])   # amendment 1: mirrored, every unit at mean place 18.5
for _b, _keys in L5S_SITTINGS.items():
    RULES_FILE[_b] = 'BATCH-L5S-RULES.md'
    BATCH[_b] = {a: (f'{k} {L5S_LINES[k]}', [L5S_LINES[k]], rf'H:^EDEN_ENV {L5S_LINES[k]}=') for a, k in zip(L5S_ARMS, _keys)}
    BATCH[_b]['s'] = ('store control', [], None)
    OFF[_b] = {a: [f'off: {L5S_LINES[k]} unset (its own default), ONE line ({k}, from L5\'s {k[0]} mix). ON ITS OWN STORE l5s-{k}.',
                   'A test, not a removal: nothing changes in the play settings.'] for a, k in zip(L5S_ARMS, _keys)}
    OFF[_b]['s'] = ['store control: the control env unchanged, ON ITS OWN STORE l5-s (built at the title, proved 7 Dec).',
                    'The singles of this sitting are called against it.']
    MARK[_b] = {a: x[2] for a, x in BATCH[_b].items()}
    REPORT[_b] = {a: [] for a in BATCH[_b]}
    ORDERS[_b] = (L5S_ORDER3 if len(_keys) == 3 else list('CsCaCbCsCbCsCsCasCbCaCsCaCsCsCbC') if len(_keys) == 2
                  else list('CsCaCCsCCsCsCasCCaCsCaCsCsCC'))
    MINC[_b] = 13; MINS[_b] = 6
    CUT_CLOSE_OK.add(_b); SEVEN.add(_b); STORE_CONTROL.add((_b, 's'))
    STORE_ARM.update({(_b, a): f'l5s-{k}' for a, k in zip(L5S_ARMS, _keys)}); STORE_ARM[(_b, 's')] = 'l5-s'
# 9C = 9c step 2: the 25 memory lines phase 4 called quiet handheld, off together, DOCKED (8 Dec, BATCH-9C-RULES.md).
# D0 (8 docked controls, 8 Dec) set the base: the control env unchanged, on ws2. One block, as 9B's; three things are new
# and apply to 9C only: the console is docked (CONSOLE, DOCKED), every removed line's echo is checked both ways (ECHO),
# and the arm needs 6 counting starts for a quiet call (MINA).
NINEC = [n for n in NINEB if n not in ('EDEN_MEMORY_REPORT_THREAD', 'EDEN_JIT_FCMP_ADC', 'EDEN_JIT_CHECKBIT_FLAGS', 'EDEN_JIT_R13',
         'RADV_PS5_DISK_CACHE_PUT_NEW', 'RADV_PS5_DISK_CACHE_ZLIB_LEVEL', 'EDEN_UP_DRIVER_CACHE_EVERY', 'EDEN_UP_FIRST_START_LIST_WRITE',
         'EDEN_UP_FRITCHII_WIDEAFF', 'EDEN_UP_OOT_FAST_LOOKUP', 'EDEN_UP_OOT_POLL_BACKOFF', 'EDEN_NX2_RADV_MESH_COMPUTE_LATE_DEREFS',
         'EDEN_NX2_TRANSCODE_WAIT')]
assert len(NINEC) == 25
BATCH['9C'] = {'q': ('the 25 memory lines', NINEC, r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under')}
OFF['9C'] = {'q': ['off: the 25 memory lines phase 4 called quiet handheld, each unset (its own default), all at once: load hold (and its',
                   'free MiB), heap hold at load, refill and spare, reserve floor, reserved tables, DMA scratch, scratch release, keep arenas,',
                   'preload all, IR free (boot and play), the memory gate (MiB, ms, workers), keep boot pipelines and its floor, max size,',
                   'short collect, OOM spare frames, area budget, JIT page reuse, JIT cache, kernel resource cap. With the reserve floor out',
                   'JIT_RESERVE_LEND lends nothing; with load hold out its drain step goes too. DOCKED, 1x. A test, not a removal.']}
MARK['9C'] = {'q': r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under'}
REPORT['9C'] = {'q': [('GPU bad_alloc caught', r'^EDEN_UP_GPU_BADALLOC')]}
ORDERS['9C'] = 'C q q C q C C q q C C q C q q C'.split()   # the rules' order (Q there): mean places 8.5 and 8.5
MINC['9C'] = 7
CUT_CLOSE_OK.add('9C'); SEVEN.add('9C')
CONSOLE = {'9C': 'base PS5, docked, 1x'}   # every other batch: handheld, 1x
DOCKED = {'9C': r'launch: Console mode: Docked'}   # a start without this stderr line ran handheld: void
ECHO = {'9C'}   # heap.log echoes every removed line in every control and none in the arm
MINA = {'9C': 6}   # arm starts a quiet call needs (else 4)
# 9CF = 9C split by memory family (8 Dec, BATCH-9CF-RULES.md): 9C moved the field walk only (-0.43 fps); each family
# alone against 12 docked controls, L7W's order pattern. Proof: the echo both ways (ECHO), plus the gate line (p) and
# the JIT page-reuse counter and cache-size line (j), present in every other start and absent in that arm (MARK, MARK2).
NINECF = {'h': ('load and heap holds', ['EDEN_UP_LOAD_HOLD', 'EDEN_UP_LOAD_HOLD_FREE_MIB', 'EDEN_UP_HEAP_HOLD_AT_LOAD', 'EDEN_UP_HEAP_HOLD_REFILL_MIB', 'EDEN_UP_HEAP_HOLD_SPARE_MIB']),
          'v': ('reserves', ['EDEN_GUEST_RESERVE_FLOOR', 'EDEN_UP_RESERVE_TABLES', 'EDEN_UP_DMA_SCRATCH_MIB']),
          'e': ('heap', ['EDEN_AREA_CHANGE_SCRATCH_RELEASE', 'EDEN_HEAP_KEEP_ARENAS']),
          'p': ('pipelines', ['EDEN_NX2_PRELOAD_ALL_PIPELINES', 'EDEN_UP_IR_FREE', 'EDEN_UP_IR_FREE_RUNTIME', 'EDEN_PIPELINE_MEMORY_GATE_MIB', 'EDEN_PIPELINE_MEMORY_GATE_MS', 'EDEN_PIPELINE_MEMORY_GATE_WORKERS', 'EDEN_UP_KEEP_BOOT_PIPELINES', 'EDEN_UP_KEEP_BOOT_PIPELINES_FLOOR_MIB', 'MESA_SHADER_CACHE_MAX_SIZE']),
          't': ('texture cache', ['EDEN_UP_TC_SHORT_COLLECT', 'EDEN_UP_TC_OOM_SPARE_FRAMES', 'EDEN_UP_AREA_BUDGET']),
          'j': ('JIT and kernel', ['EDEN_JIT_PAGE_REUSE', 'EDEN_JIT_CACHE_MIB', 'EDEN_KERNEL_RESOURCE_MIB'])}
_cf = [n for _, (_, ls) in NINECF.items() for n in ls]
assert len(_cf) == 25 and len(set(_cf)) == 25 and set(_cf) == set(NINEC), sorted(set(_cf) ^ set(NINEC))
_CFMARK = {'p': r'E:EDEN_PIPELINE_MEMORY_GATE: builds take turns under', 'j': r'H:^EDEN_JIT_PAGE_REUSE groups='}
BATCH['9CF'] = {a: (nm, ls, _CFMARK.get(a)) for a, (nm, ls) in NINECF.items()}
OFF['9CF'] = {a: [f'off: the {nm} family of 9C\'s 25 memory lines, each unset (its own default): {", ".join(ls)}.'] for a, (nm, ls) in NINECF.items()}
OFF['9CF']['v'].append('With the reserve floor out JIT_RESERVE_LEND lends nothing.')
OFF['9CF']['h'].append('With load hold out its drain step goes too; pressure drain stays on.')
OFF['9CF']['j'].append('JIT_TABLE stays on, so page reuse would act; the code caches take their built sizes.')
for _a in OFF['9CF']: OFF['9CF'][_a].append('DOCKED, 1x. A test, not a removal.')
MARK['9CF'] = {a: x[2] for a, x in BATCH['9CF'].items()}
MARK2 = {('9CF', 'j'): r'^EDEN_JIT_CACHE_MIB '}   # a second line that is in every start but this arm's
REPORT['9CF'] = {a: [('GPU bad_alloc caught', r'^EDEN_UP_GPU_BADALLOC')] for a in NINECF}
ORDERS['9CF'] = ('j h C v e C p t C t p C e v C h j C ' 'C j h C v e C p t C t p C e v C h j').split()   # mirrored: every unit's mean place 18.5
MINC['9CF'] = 10
CUT_CLOSE_OK.add('9CF'); SEVEN.add('9CF')
CONSOLE['9CF'] = 'base PS5, docked, 1x'
DOCKED['9CF'] = DOCKED['9C']
ECHO.add('9CF')
MINA['9CF'] = 3
VI2W = re.compile(r'^\[\s*([\d.]+)\].*nx2:vi2 5 s: \d+ frames, [\d.]+ fps, mean [\d.]+ ms, 1% low [\d.]+ ms, worst ([\d.]+) ms')

def after_window_extra(d, stk):
    """RT's reported numbers (BATCH-RT-RULES.md): median fps and back busy (ms a frame) of eglog's windows in the same
    after-the-black window. (None, None) if it can't be placed."""
    eg = str(pathlib.Path(stk).parent / 'eglog')
    if eg not in sys.path: sys.path.insert(0, eg)
    import probes, eglog
    w = probes.marks(pathlib.Path(d), assume_field=True)['after']
    if not w: return None, None
    ws = [x for x in eglog.load(str(d)).windows if w[0] <= x.t <= w[1]]
    f = [x.fps for x in ws if x.fps]; bb = [x.back_busy_ms_per_frame for x in ws if x.back_busy_ms_per_frame]
    return (round(st.median(f), 2) if f else None), (round(st.median(bb), 1) if bb else None)

def after_window_worst(d, stk):
    """The median worst frame of the 5 s windows in the scorer's after-the-black window (eglog probes.marks: 70 s after
    the load's low point to script_done + 10 s, on the app clock). None if the window can't be placed."""
    eg = str(pathlib.Path(stk).parent / 'eglog')
    if eg not in sys.path: sys.path.insert(0, eg)
    import probes
    w = probes.marks(pathlib.Path(d), assume_field=True)['after']
    if not w: return None
    v = [float(m.group(2)) for l in probes._read(pathlib.Path(d), 'eden_log.txt').split('\n') if (m := VI2W.match(l)) and w[0] <= float(m.group(1)) <= w[1]]
    return round(st.median(v), 1) if v else None

def settings(p): return [l for l in pathlib.Path(p).read_text().split('\n') if re.match('[A-Z]', l)]
def control(P): return [f'EDEN_TEST_SCRIPT={SCRIPT}' if l.startswith('EDEN_TEST_SCRIPT=') else l for l in settings(P / 'env-control/env.txt')]
def hits(x, rx):
    """Lines of a start that match rx: None matches nothing; 'E:...' is searched in eden_log.txt, else in stderr;
    'LAST:...' gives a value instead, group 1 of the last stderr line that matches."""
    if rx is None: return 0
    if rx.startswith('LAST:'):   # a value, not a count: group 1 of the last matching stderr line (0 if none)
        m = [re.search(rx[5:], l) for l in x['lines']]; m = [g for g in m if g]
        return int(m[-1].group(1)) if m else 0
    if rx.startswith('E:'): return sum(1 for l in x.get('elines', []) if re.search(rx[2:], l))
    if rx.startswith('H:'): return sum(1 for l in x.get('hlines', []) if re.search(rx[2:], l))   # heap.log = the app's stdout (L7W amendment 1)
    return sum(1 for l in x['lines'] if re.search(rx, l))

def plan(b):
    n = {}; out = []
    for i, a in enumerate(ORDERS[b], 1):
        n[a] = n.get(a, 0) + 1
        out.append((i, a, n[a], f'runM1{b}-{i:02d}-{"C" if a == "C" else a.upper()}{n[a]}'))
    return out

def rules(b):
    f = pathlib.Path(__file__).parent / RULES_FILE.get(b, f'BATCH-{b}-RULES.md')
    assert f.exists(), f'no frozen rules for batch {b}: {f.name}'
    return f, hashlib.sha1(f.read_bytes()).hexdigest()[:12]

def make(P, b, O, only_missing=False):
    rf, rsha = rules(b)
    if not only_missing: assert not any((O / r).exists() for *_, r in plan(b)), 'folders already exist: nothing written'
    script = P / 'runRC-1-C1/script.txt'
    if not script.exists(): script = P / 'sessions/2026-11-22/runs/runRC-1-C1/script.txt'
    assert hashlib.sha1(script.read_bytes()).hexdigest()[:12] == SHA
    for i, a, n, r in plan(b):
        if only_missing and (O / r).exists(): continue   # 'extra': starts an amendment added, the made ones untouched
        d = O / r; d.mkdir(parents=True); shutil.copy(script, d / 'script.txt')
        name, rm, _ = BATCH[b][a] if a != 'C' else ('control', [], '')
        sc = (b, a) in STORE_CONTROL
        body = [l for l in ctl(P, b) if l.split('=', 1)[0] not in rm] + added(b, a)
        N, NC, NA = sizes(b); per = ORDERS[b].count(a)
        head = [f'# {r} - batch {b}, start {i} of {N}. ' + (f'CONTROL {n} of {NC}: the control env, ' + (f'plus {", ".join(BASE[b])} (every start of this batch).' if b in BASE else 'unchanged.') if a == 'C' else f'{name.upper()} {n} of {per}: the control env unchanged, on its own store.' if sc else f'{name.upper()} OUT {n} of {per}: the control env minus {", ".join(rm)}.' if not added(b, a) else f'{name.upper()} ON {n} of {per}: the control env plus {", ".join(added(b, a))}.'),
         '# For the alpha T186 (01.219.028) as installed. DO NOT accept an update the launcher offers.',
         *([f'# CONSOLE: {CONSOLE[b]}, set in the app\'s menu before the sitting. A start whose stderr lacks "Console mode: Docked" is void.'] if b in DOCKED else []),
         *[f'# {t}' for t in (OFF[b][a] if a != 'C' else [])],
         f'# Rules: {rf.name}, sha1 {rsha}, frozen before start 1. Read against this batch\'s own controls only ({MINC[b]} eligible or more).',
         '# STOP: after a second crash in the same arm, skip that arm\'s remaining starts (the controls go on).',
         *(['# FIRST START OF THE BATCH: copy it back and have its boot checked before start 2.'] if i == 1 else []),
         '# ON THE CONSOLE, every start:',
         '#   0. close the app FULLY from the home screen (after a crash it reopens itself). Delete /data/eglantineps5/user/cache',
         '#      and /data/eglantineps5/cache WHOLE. Upload warm-restore/\'s user and cache. Look: both exist, no failed file.',
         f'#   1. rename /data/eglantineps5/logs to logs.before-{r};',
         '#   2. create an empty /data/eglantineps5/test-boot-once;',
         f'#   3. this env.txt over PPSA98515/env.txt; script.txt in /data/eglantineps5/ as {SCRIPT};',
         '#   4. the field save is the newest entry (after play it is not: keep a copy of the play save, then import);',
         '#   5. open the app, press nothing. 6 to 8 minutes after the screen goes black at the gate create an empty',
         '#      /data/eglantineps5/test-quit and let the app finish closing. If it crashes, leave it.',
         *([f'# BOTH SIDES: {", ".join(BASE[b])} is in every start of this batch, controls and arm alike.'] if b in BASE else []),
         (f"# Counts only on the {SEED[b]['copy']} boot: {SEED[b]['text']}." if b in SEED else f'# ITS OWN STORE: restored from {STORE_ARM[(b, a)]}; counts only on that store\'s boot ({b}-STORES.json, from its proof start).' if (b, a) in STORE_ARM else '# Counts only if the boot reads: reused (80770 pipelines), 80770 known, 3 records read (3 own, Total Pipeline Count: 4.'),
         '# Copy back, flat, into this folder: user/log/eden_log.txt and everything in the new logs/.']
        (d / 'env.txt').write_text('\n'.join(head + body) + '\n')
        j = dict(run_id=r, control=a == 'C', intended_cache='warm', route=SCRIPT, route_sha1_12=SHA,
                 build=dict(tag='alpha-T186', note='the release eboot as installed, 01.219.028'), firmware='13.60',
                 console=CONSOLE.get(b, 'base PS5, handheld, 1x'), env_from='env-control/env.txt: the script line changed' + (f' and {len(rm)} line(s) removed' if rm else '') + (f' and {len(added(b, a))} line(s) added' if added(b, a) else '') + (f' and {len(BASE[b])} line(s) added on both sides' if b in BASE else ''),
                 intent=f'Phase 4 M1B-F batch {b}: ' + ('control, interleaved, whole cache restored first.' if a == 'C' else (f'{name} on (log only), against this batch\'s own controls.' if added(b, a) else f'{name}: the control env on its own title-built store.' if sc else f'{name} out, against this batch\'s own controls.')),
                 batch=f'M1 batch {b}', batch_position=i, rules_sha1_12=rsha,
                 **({'cache_copy': f"{SEED[b]['copy']} (the clean seed, BATCH-{b}-RULES.md)"} if b in SEED else {}),
                 **({'cache_copy': f"{STORE_ARM[(b, a)]} (this arm's own store, BATCH-{b}-RULES.md)"} if (b, a) in STORE_ARM else {'cache_copy': 'ws2 (the shared warm store)'} if any(k[0] == b for k in STORE_ARM) else {}),
                 **({'lines_added_both_sides': list(BASE[b])} if b in BASE else {}))
        if a != 'C': j['arm'] = dict(name=f'M1{b}-{a}', unit=name, lines_removed=rm, **({'lines_added': added(b, a)} if added(b, a) else {}))
        (d / 'declared.json').write_text(json.dumps(j, indent=2) + '\n')
    check(P, b, O)

def check(P, b, O):
    C = ctl(P, b); bad = []; _, rsha = rules(b)
    stamp = set(json.loads((pathlib.Path(__file__).parent / 'ledger27.json').read_text()) and
                [r['name'] for r in json.loads((pathlib.Path(__file__).parent / 'ledger27.json').read_text())['rows'] if r['own_shader_store']]) | {'EDEN_UP_CANONICAL_KEYS'}
    # 29 Nov: the alpha's own TranslationSwitches list too (vk_pipeline_prep.cpp:61); the ledger misses EDEN_NX2_TRANSCODE_WAIT
    stamp |= set((pathlib.Path(__file__).parent / 'translation-switches-alpha-t186.txt').read_text().split()) | {'EDEN_UP_SHADER_PREP_SOURCE_STAMP'}
    # 30 Nov (Vampinity, D2 discussioncomment-20010678): with the source stamp on, as in the control, the store hash skips
    # SkippedInSourceMode's two lines (vk_pipeline_prep.cpp:330), so they leave the store as it is
    if 'EDEN_UP_SHADER_PREP_SOURCE_STAMP=1' in C: stamp -= {'EDEN_NX2_TRANSCODE_WAIT', 'EDEN_NX2_PRELOAD_ALL_PIPELINES'}
    for a, (name, rm, _) in BATCH[b].items():
        if (b, a) in STORE_ARM and (b, a) not in STORE_CONTROL and not set(rm) & stamp: bad.append(f'{name}: on its own store, but none of its lines is in the store\'s name')
        for n in rm:
            if not any(l.startswith(n + '=') for l in C): bad.append(f'{name}: {n} is not in the control')
            if n in stamp and (b, a) not in STORE_ARM: bad.append(f'{name}: {n} changes the shader store')
            if n.startswith('EDEN_TEST'): bad.append(f'{name}: a harness line')
        for l in added(b, a):   # I1: an added line must be new to the control, keep the store, and be in the installed eboot
            n = l.split('=', 1)[0]
            if any(c.startswith(n + '=') for c in C): bad.append(f'{name}: {n} is already in the control')
            if n in stamp: bad.append(f'{name}: {n} changes the shader store')
            eboot = P / 'alpha-T186/PPSA98515/eboot.bin'
            if n.encode() not in eboot.read_bytes(): bad.append(f'{name}: {n} is not in the installed eboot')
    for l in BASE.get(b, {}):   # DG: a line added on both sides must be new to the control, keep the store, be in the eboot
        n = l.split('=', 1)[0]
        if any(c.startswith(n + '=') for c in control(P)): bad.append(f'both sides: {n} is already in the control')
        if n in stamp: bad.append(f'both sides: {n} changes the shader store')
        if n.encode() not in (P / 'alpha-T186/PPSA98515/eboot.bin').read_bytes(): bad.append(f'both sides: {n} is not in the installed eboot')
    for i, a, n, r in plan(b):
        d = O / r; rm = BATCH[b][a][1] if a != 'C' else []
        if not d.is_dir(): bad.append(f'{r}: missing'); continue
        if settings(d / 'env.txt') != [l for l in C if l.split('=', 1)[0] not in rm] + added(b, a): bad.append(f'{r}: settings are not the control minus (or plus) its lines')
        if hashlib.sha1((d / 'script.txt').read_bytes()).hexdigest()[:12] != SHA: bad.append(f'{r}: script')
        j = json.loads((d / 'declared.json').read_text())
        if j.get('control') is not (a == 'C') or j.get('intended_cache') != 'warm' or j.get('run_id') != r: bad.append(f'{r}: declaration')
        if j.get('console') != CONSOLE.get(b, 'base PS5, handheld, 1x'): bad.append(f'{r}: console declaration')
        if b in SEED and j.get('cache_copy', '').split(' ')[0] != SEED[b]['copy']: bad.append(f'{r}: cache copy declaration')
        if (b, a) in STORE_ARM and j.get('cache_copy', '').split(' ')[0] != STORE_ARM[(b, a)]: bad.append(f'{r}: cache copy declaration')
        if j.get('rules_sha1_12') != rsha or f'sha1 {rsha}' not in (d / 'env.txt').read_text(): bad.append(f'{r}: the rules changed since the folders were made')
        if a != 'C' and (j.get('arm', {}).get('lines_removed') != rm or j.get('arm', {}).get('lines_added', []) != added(b, a)): bad.append(f'{r}: arm declaration')
    pos = {a: round(st.mean([i for i, x in enumerate(ORDERS[b]) if x == a]), 6) for a in [*BATCH[b], 'C']}   # 6 Dec: means, not sums (arms of unequal size), controls too
    if len(set(pos.values())) != 1: bad.append('order: the arms do not share a mean place')
    print(f'batch {b}:', f'OK, {sizes(b)[0]} folders' if not bad else '\n  '.join(['FAULTS'] + bad))
    if bad: sys.exit(1)

def row(P, d, stk, b=None, a=None):
    sys.path.insert(0, str(stk)); import stk_score
    v = re.match(r'stk_score (\d+)', stk_score.SCORER_VERSION)
    assert v and int(v.group(1)) >= 10, 'scorer 10 or newer: 9 has no worst after the black and reads a crash as its relaunch'
    alpha = P / 'alpha-T186/PPSA98515/env.txt'
    if b in BASE:   # 3 Dec (DG amendment 1): a line added on both sides counts as the control's, so the scorer's one-line
        import tempfile   # rule (swap-ahead) still holds; without this no DG control is eligible
        with tempfile.NamedTemporaryFile('w', suffix='-alpha-env.txt', delete=False) as t:
            t.write(alpha.read_text().rstrip('\n') + '\n' + '\n'.join(BASE[b]) + '\n')
        try:
            r = stk_score.score_run(d, t.name)
        finally:
            os.unlink(t.name)
    else:
        r = stk_score.score_run(d, str(alpha))
    warm = (r['cache_class'], r['pipelines_known'], r['own_records'], r['total_pipeline_count']) == ('warm', 80770, 3, 4)
    warm3 = (r['cache_class'], r['pipelines_known'], r['own_records']) == ('warm', 80770, 3)
    if b in SEED:   # DG: the clean seed's boot instead (own records reported, not required)
        s = SEED[b]; warm = warm3 = (r['shader_store'], r['store_state'], r['pipelines_known'], r['left_to_prepare'], r['total_pipeline_count'], bool(r['driver_cache_loaded'])) == ('prep_5093ab9e', 'reused', s['known'], 0, s['tpc'], s['driver'])
    if (b, a) in STORE_ARM:   # L5: the arm's own store, exactly as its proof start booted it (no boot yet: never warm)
        want = store_boots(b).get(a)
        warm = warm3 = bool(want) and all(r.get(k) == want.get(k) for k in STORE_BOOT)
    name = r['logs_read'] if 'logs_read' in r else 'main'
    f = pathlib.Path(d) / (name.split('.', 1)[1] + '-stderr.log' if name.startswith('crash_copy.') else 'stderr.log')
    L = f.read_text(errors='replace').split('\n') if f.exists() else []
    ef = pathlib.Path(d) / (name.split('.', 1)[1] + '-eden_log.txt' if name.startswith('crash_copy.') else 'eden_log.txt')
    EL = ef.read_text(errors='replace').split('\n') if ef.exists() else []
    hf = pathlib.Path(d) / (name.split('.', 1)[1] + '-heap.log' if name.startswith('crash_copy.') else 'heap.log')
    HL = hf.read_text(errors='replace').split('\n') if hf.exists() else []
    bl = next((i for i, l in enumerate(L) if 'wait_met line=92' in l), None)
    e = next((i for i, l in enumerate(L) if 'script_end' in l), len(L))
    dr = [int(x) for l in L[:bl] if 'RADV_PS5_MEMORY' in l for x in re.findall(r'available_mib=(\d+)', l)] if bl is not None else []
    lv = [int(m.group(1)) for l in L[:bl] if (m := re.match(r'EDEN_MEM_CENSUS_POOL .*?\blive=(\d+)', l))] if bl is not None else []
    return dict(warm=warm, warm3=warm3, tpc=r['total_pipeline_count'], elines=EL, hlines=HL, ok=r['survival_result'] == 'completed', crashed=r['survival_result'] == 'crashed', end_kind=r['end_kind'], eligible=warm and r['control_eligible'], cut_late=warm and not r['control_eligible'] and bool(r['window_comparable']) and bool(r['start_ok']) and r['end_kind'] == 'log_cut' and (r.get('tail_after_script_s') or 0) >= 10 and (pathlib.Path(d) / 'runner-warm-note.json').exists(),
                refusals=r['graphics_refusals'], black=dr[-1] if dr else None, live=lv[-1] if lv else None, u16=r['seconds_under_16_mib'],
                worst=r.get('worst_after_black_ms'), load=r['load_s'], walk=r['win_field_walk_fps'], lines=L[:e],
                awin=after_window_worst(d, stk),
                own=r['own_records'], waits=[int(m.group(1)) for l in L[:e] if l.startswith('EDEN_UP_FAULT_WAIT end') and (m := re.search(r'waited_ms=(\d+)', l))],
                outcomes=[m.group(1) for l in L[:e] if l.startswith('EDEN_UP_FAULT_WAIT end') and (m := re.search(r'outcome=(\S+)', l))],
                shapes=len({m.group(1) for l in L[:e] if (m := re.match(r'EDEN_GRAPHICS_MEMORY image (.*?) found no memory', l))}))

def env_ran(b, a, x):
    """The units whose boot line is not as this start's env says. Empty: the right env ran."""
    bad = [BATCH[b][u][0] for u, m in MARK[b].items() if m is not None and bool(hits(x, m)) != ((u == a) if b in ADD else (u != a))]
    if (b, a) in ARM_MARK and not hits(x, ARM_MARK[(b, a)]): bad.append(BATCH[b][a][0] + ' (its off value not seen)')
    bad += [f'{l} (both sides) not seen' for l, m in BASE.get(b, {}).items() if not hits(x, m)]
    if b in DOCKED and not hits(x, DOCKED[b]): bad.append('not a docked boot (the menu was not set)')
    for (mb, mu), m in MARK2.items():   # 9CF: a second proof line, absent only in its own arm
        if mb == b and bool(hits(x, m)) != (mu != a): bad.append(f'{BATCH[b][mu][0]}: {m} ' + ('seen' if mu == a else 'not seen'))
    if b in ECHO:   # 9C, 9CF: every removed line echoed in heap.log in a control, none in the arm
        for u, (nm, rm, _) in BATCH[b].items():
            seen = [n for n in rm if hits(x, rf'H:^EDEN_ENV {re.escape(n)}=')]
            if u == a and seen: bad.append(f'{nm}: {len(seen)} of its lines echoed ({seen[0]} ...)')
            if u != a and len(seen) != len(rm): bad.append(f'{nm}: {len(rm) - len(seen)} of its lines not echoed')
    return bad

def start(P, b, O, n, stk):
    _, a, _, r = plan(b)[n - 1]; x = row(P, O / r, stk, b, a); bad = env_ran(b, a, x)
    if (b, a) in TPC_FREE and x['warm3']: x['warm'] = True; print(f"  Total Pipeline Count {x['tpc']} (free for this arm)")
    if b in CUT_CLOSE_OK and a == 'C' and x['cut_late']: x['eligible'] = True; print('  log cut at the close, after the window: counts (amendment 2)')
    if b in SEED: print(f"  boot {'the ' + SEED[b]['copy'] + ' boot, as required' if x['warm'] else 'NOT the ' + SEED[b]['copy'] + ' boot (' + SEED[b]['text'] + '): not counted'}; own records {x['own']}; fault waits {len(x['waits'])}, longest {max(x['waits'], default=0)} ms, over 2000 ms {sum(w > 2000 for w in x['waits'])}")
    print(f"{r}: boot {'warm, as required' if x['warm'] else 'NOT warm: not counted'}; "
          + ('settings as written' if not bad else 'WRONG SETTINGS RAN: ' + ', '.join(bad)))
    print('  ' + ('completed' if x['ok'] else 'crashed' if x['crashed'] else 'not completed')
          + (f", eligible control {x['eligible']}" if a == 'C' else ''), {k: x[k] for k in (*NUMS, 'shapes')})

def perm(a, b):
    pool = a + b; obs = abs(st.mean(a) - st.mean(b)); T = sum(pool); n, N = len(a), len(pool)
    h = t = 0
    for c in itertools.combinations(range(N), n):
        s = sum(pool[i] for i in c); t += 1
        h += abs(s / n - (T - s) / (N - n)) >= obs - 1e-9
    return h / t

def compare(X, C, keys=NUMS):
    out = {}
    for k in keys:
        a = [x[k] for x in X if x[k] is not None]; b = [x[k] for x in C if x[k] is not None]
        out[k] = (min(a), max(a), min(b), max(b), perm(a, b)) if len(a) >= 4 and len(b) >= 4 else None
    return out

def read(P, b, O, stk):
    _, rsha = rules(b)
    got = [(a, r, row(P, O / r, stk, b, a)) for i, a, n, r in plan(b) if (O / r / 'stderr.log').exists()]
    for a, r, x in got:
        if (b, a) in TPC_FREE and x['warm3']: x['warm'] = True
        if b in CUT_CLOSE_OK and a == 'C' and x['cut_late']: x['eligible'] = True
    for a, r, x in got:
        assert json.loads((O / r / 'declared.json').read_text()).get('rules_sha1_12') == rsha, f'{r}: the rules changed since the folders were made'
        if wrong := env_ran(b, a, x):
            print(f"  {r}: wrong settings ran ({', '.join(wrong)}), not counted")
            x['warm'] = x['eligible'] = False; x['env_wrong'] = True
    C = [x for a, _, x in got if a == 'C' and x['eligible'] and x['ok']]
    cr = sum(x['crashed'] for a, _, x in got if a == 'C' and x['warm'])
    print(f'batch {b}: {len(got)} of {sizes(b)[0]} back, {len(C)} eligible controls')
    for a, r, x in got:
        if x.get('env_wrong'): continue
        if not x['warm']: print(f'  {r}: boot not warm, not counted')
        elif a == 'C' and not x['eligible']: print(f'  {r}: not an eligible control')
    if len(C) < MINC[b]: print(f'HOLD: fewer than {MINC[b]} eligible controls'); return
    SC = [k for k in BATCH[b] if (b, k) in STORE_CONTROL]
    S = [x for k, _, x in got if k in SC and x['warm'] and x['ok']]; scr = sum(x['crashed'] for k, _, x in got if k in SC and x['warm'])
    for a, (name, rm, rx) in BATCH[b].items():
        X = [x for k, _, x in got if k == a and x['warm']]
        crashed = sum(x['crashed'] for x in X); live = [x for x in X if x['ok']]
        count = lambda x: hits(x, rx)
        shown = all(count(x) for x in C); gone = all(count(x) <= ALLOW.get((b, a), 0) for x in X)
        cap = CAP.get((b, a))
        if cap == 'count':
            ca, cc = [count(x) for x in live], [count(x) for x in C]
            gone = bool(ca) and (max(ca) < min(cc) or min(ca) > max(cc))
        elif cap == 'no harm': gone = False
        if crashed and not cr and not (SC and a not in SC and scr): print(f'{name}: MOVED, harm the controls do not show ({crashed} crashed)'); continue
        if len(live) < 4: print(f'{name}: HOLD, {len(live)} of 4 starts'); continue
        if SC:   # L5 amendment 2: s against the controls reads the store's build; m and r are called against s
            K7 = {**NUMS, **NUMS7} if b in SEVEN else NUMS; Rc = compare(live, C, K7)
            ex = lambda Z: [after_window_extra(O / r, stk) for k, r, x in Z]
            if a in SC:
                mv = [k for k, v in Rc.items() if v and v[4] < P_MOVE]
                print(f"{name} ({len(live)} starts): " + ('MOVED on ' + ', '.join(LABELS[k] for k in mv) + ': the title-built store differs from ws2' if mv else "quiet: the store's build, no change seen"))
                ref, lab = C, 'controls'
            elif len(S) < MINS[b]:
                print(f'{name}: HOLD on the lines: {len(S)} store-control starts count, fewer than {MINS[b]} (rerun s first)'); mv = []; ref, lab = C, 'controls'
            else:
                R = compare(live, S, K7); mv = [k for k, v in R.items() if v and v[4] < P_MOVE]
                print(f"{name}: " + ('MOVED (the lines) on ' + ', '.join(LABELS[k] for k in mv) if mv else 'quiet: the lines, no change seen against the store control')
                      + f" | proof in the controls {'all' if all(count(x) for x in C) else 'NOT all'}, absent in the arm {'yes' if gone else 'NO'}")
                ref, lab = S, 'store control'
                for k, v in R.items():
                    if v: print(f'    {LABELS[k]:26} arm {v[0]:g}-{v[1]:g}  store control {v[2]:g}-{v[3]:g}  p {v[4]:.4f}')
            ds, dr = [x['shapes'] for x in live], [x['shapes'] for x in ref]; dp = perm(ds, dr)
            if mv == ['refusals'] and dp >= P_MOVE: print('    only the tries moved: "retries moved", not "memory moved"')
            print(f"    {'distinct failed images':26} arm {min(ds)}-{max(ds)}  {lab} {min(dr)}-{max(dr)}  p {dp:.4f} (reported beside the tries)")
            print('    against the controls' + (':' if a in SC else ' (the lines and the store together; reported, not tested):'))
            for k, v in Rc.items():
                if v: print(f'    {LABELS[k]:26} arm {v[0]:g}-{v[1]:g}  controls {v[2]:g}-{v[3]:g}  p {v[4]:.4f}')
            print(f"    {'after-black fps, back ms':26} arm {ex([(k, r, x) for k, r, x in got if k == a and x['warm']])}  controls {ex([(k, r, x) for k, r, x in got if k == 'C' and x['eligible'] and x['ok']])} (reported, not tested)")
            continue
        R = compare(live, C, {**NUMS, **NUMS7} if b in SEVEN else NUMS); mv = [k for k, v in R.items() if v and v[4] < P_MOVE]
        if not mv and len(live) < MINA.get(b, 4): print(f'{name}: HOLD, {len(live)} of {MINA[b]} starts count and nothing moved'); continue
        if b in ADD: print(f"{name}: " + ('MOVED on ' + ', '.join(LABELS[k] for k in mv) + ' (the instrument costs: its readings carry it)' if mv else 'quiet: no cost seen'))
        elif b == 'DG': print(f"{name}: " + ('MOVED on ' + ', '.join(LABELS[k] for k in mv) if mv else 'no number moved') + ' (the call is the CALL line below)')
        else: print(f"{name}: " + ('MOVED on ' + ', '.join(LABELS[k] for k in mv) if mv else 'quiet: ' + ('removed, no change seen' if shown and gone else 'removed, no harm seen'))
              + f" | proof in the controls {'all' if shown else 'NOT all'}, absent in the arm {'yes' if gone else 'NO'}")
        ds, dc = [x['shapes'] for x in live], [x['shapes'] for x in C]; dp = perm(ds, dc)
        if mv == ['refusals'] and dp >= P_MOVE: print('    only the tries moved: "retries moved", not "memory moved"')
        print(f"    {'distinct failed images':26} arm {min(ds)}-{max(ds)}  controls {min(dc)}-{max(dc)}  p {dp:.4f} (reported beside the tries)")
        for k, v in R.items():
            if v: print(f'    {LABELS[k]:26} arm {v[0]:g}-{v[1]:g}  controls {v[2]:g}-{v[3]:g}  p {v[4]:.4f}')
        if b in SEVEN:
            ex = lambda Z: [after_window_extra(O / r, stk) for k, r, x in Z]
            print(f"    {'after-black fps, back ms':26} arm {ex([(k, r, x) for k, r, x in got if k == a and x['warm']])}  controls {ex([(k, r, x) for k, r, x in got if k == 'C' and x['eligible'] and x['ok']])} (reported, not tested)")
        if b not in SEVEN:
            v7 = compare(live, C, NUMS7)['awin']
            if v7: print(f"    {NUMS7['awin']:26} arm {v7[0]:g}-{v7[1]:g}  controls {v7[2]:g}-{v7[3]:g}  p {v7[4]:.4f} (reported, not tested: not in these rules)")
        for lab, rx2 in REPORT.get(b, {}).get(a, []):
            n = lambda x: hits(x, rx2)
            print(f"    {lab:26} arm {[n(x) for x in live]}  controls {[n(x) for x in C]} (reported, not tested)")
        if b == 'DG':   # BATCH-DG-RULES.md: the waits, the sorted loads, and the calls
            for lab, Z in (('arm', live), ('controls', C)):
                print(f"    fault waits, {lab:8}: " + ', '.join(f"{len(x['waits'])} (longest {max(x['waits'], default=0)}, over 2 s {sum(w > 2000 for w in x['waits'])})" for x in Z))
            print('    wait outcomes:', dict(sorted({o: sum(x['outcomes'].count(o) for x in live + C) for x in live + C for o in x['outcomes']}.items())))
            print('    loads, sorted:', ', '.join(f"{v:g} {k}" for v, k in sorted([(x['load'], 'g') for x in live if x['load'] is not None] + [(x['load'], 'C') for x in C if x['load'] is not None])))
            long_wait = any(w > 2000 for x in C for w in x['waits']); v = R.get('load')
            faster = bool(v) and v[4] < P_MOVE and st.mean([x['load'] for x in live]) < st.mean([x['load'] for x in C])
            print('  CALL: ' + ('REPEATED: g loads faster, p %.4f' % v[4] if faster and long_wait else
                               "DIDN'T ACT HERE: no control shows a fault wait over 2,000 ms" + (' (the load move is read as chance or as something else)' if faster else '') if not long_wait else
                               'NOT REPEATED HERE: waits over 2 s were seen and the load did not move faster' + (' (it moved the other way)' if v and v[4] < P_MOVE else '')))
        if (b, a) == ('B', 'z'):
            print(f"    {'census heap live at black':26} arm {[x['live'] for x in live]}  controls {[x['live'] for x in C]} MiB (reported, not tested)")

def aa(P, stk, runs):
    Z = [row(P, d, stk) for d in runs]; n = len(Z); t = h = 0; by = dict.fromkeys(NUMS, 0)
    for c in itertools.combinations(range(n), 4):
        R = compare([Z[i] for i in c], [Z[i] for i in range(n) if i not in c])
        m = [k for k, v in R.items() if v and v[4] < P_MOVE]
        t += 1; h += bool(m)
        for k in m: by[k] += 1
    print(f'identical controls, {n} starts, every 4 against {n - 4}: a move called in {h} of {t} ({100 * h / t:.1f}%)', by)

if __name__ == '__main__':
    c, P = sys.argv[1], pathlib.Path(sys.argv[2])
    if c == 'make': make(P, sys.argv[3], pathlib.Path(sys.argv[4]))
    elif c == 'extra': make(P, sys.argv[3], pathlib.Path(sys.argv[4]), only_missing=True)
    elif c == 'check': check(P, sys.argv[3], pathlib.Path(sys.argv[4]))
    elif c == 'read': read(P, sys.argv[3], pathlib.Path(sys.argv[4]), sys.argv[5])
    elif c == 'start': start(P, sys.argv[3], pathlib.Path(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    elif c == 'aa': aa(P, sys.argv[3], sys.argv[4:])
