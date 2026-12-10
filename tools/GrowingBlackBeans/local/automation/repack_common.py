import json, pathlib, shutil, subprocess, os
P = pathlib.Path(os.path.expanduser('~/Desktop/work/EglantinePS5-package'))
STK = os.path.expanduser('~/Desktop/work/gbb-tools/stk')
ALPHA = str(P / 'alpha-T186/PPSA98515/env.txt')
def restore_line(result_dir, r):
    """One line per start from the runner's own record (no address, no paths)."""
    if result_dir is None: return None
    f = next(pathlib.Path(result_dir).glob(f'run*-{r}/result.json'), None)
    if not f: return None
    w = json.loads(f.read_text()).get('warm_restore') or {}
    if not w.get('ok'): return 'Whole-cache restore: none recorded by the runner.'
    t = w['trees']
    return (f"Whole-cache restore before this start: copy {w['copy']} (made {w['copy_made']}), {w['files']} files, "
            f"{w['bytes']/2**30:.1f} GiB, {w['seconds']:.0f} s, at {w['at']}; read back {t['user-cache']['read_back']} + {t['cache']['read_back']} "
            f"files; user-cache digest {t['user-cache']['digest'][:12]}, cache digest {t['cache']['digest'][:12]} (the same in every start).")
def vma(d): return len(list(pathlib.Path(d).glob('mkw-vma-*')))
def pack(G, d, rid, note):
    tgt = pathlib.Path(G) / 'runs/GrowingBlackBeans' / f'2026-11-25-{rid}'
    if tgt.exists(): shutil.rmtree(tgt)
    (pathlib.Path(d) / 'NOTE.md').write_text(note)
    out = subprocess.run(['python3', '-I', f'{STK}/pack_run.py', str(d), '--out', str(G), '--id', rid, '--date', '2026-11-25', '--alpha-env', ALPHA], capture_output=True, text=True)
    if out.returncode: raise SystemExit(f'{rid} PACK FAILED {out.stdout[-600:]} {out.stderr[-600:]}')
    shutil.copy(pathlib.Path(d) / 'NOTE.md', tgt / 'NOTE.md')
    j = json.loads((tgt / 'run.json').read_text())
    def find(o, k):
        if isinstance(o, dict):
            if k in o: return o[k]
            for v in o.values():
                x = find(v, k)
                if x is not None: return x
    return find(j, 'control_eligible')
