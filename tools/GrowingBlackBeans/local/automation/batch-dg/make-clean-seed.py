"""Make the clean-seed copy cs1 from the whole-cache copy ws2, on the Pi, for batch DG (G's confirm, 1 Dec 2026).

    python3 -I make-clean-seed.py ~/ghb-runs/warm-copies/ws2 ~/ghb-runs/warm-copies/cs1
    python3 -I auto-run-wait.py --check-warm-copy ~/ghb-runs/warm-copies/cs1        (the runner's own check)

Run it from runner-31ace18/ (it imports that folder's warm_cache.py). It reads ws2 only and writes only the new
folder, which must not exist yet. Nothing on the console is touched.

The clean seed is batch D's amendment 5 (waveydude's D on the 9.40, PR #53): the user cache put back to "the store
files, prep_stores.txt and the recipe; no vulkan_*.bin, no first_start.list", and cache/radv empty. Here:
  kept     user-cache/shader/<title>/<recipe>.nx2recipe and every file of the store folder up_v1_2/ except the two
           kinds below (prep_<id>.*, prep_stores.txt, prep_shader_set.*), and user-cache/launched.json (the
           launcher's note of the last start, not a cache)
  dropped  vulkan_*.bin (the driver's pipeline cache and the canonical keys), first_start.list, user-cache/nup/
           (the unpacked-file cache's leftovers), and every file under cache/ (the driver's disk caches)
  cache/   kept as a tree with one empty folder, radv, so the console's cache/radv is there and empty at boot
The copy is written in warm_cache's own format (manifest.json, SHA256SUMS, copy.json); every kept file is copied
byte for byte, hashed again, and must match ws2's SHA-256. ws2 itself is checked first with warm_cache.check_copy.
"""
import json, os, re, shutil, sys, time
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
import warm_cache  # noqa: E402  (runner-31ace18/warm_cache.py)

DROP = [r'^shader/[^/]+/[^/]+/vulkan_[^/]*\.bin$', r'^shader/[^/]+/[^/]+/first_start\.list$', r'^nup/']
KEEP = [r'^shader/[^/]+/[^/]+\.nx2recipe$', r'^shader/[^/]+/up_v1_2/(prep_[^/]+|prep_stores\.txt)$', r'^launched\.json$']


def plan(manifest):
    """(kept, dropped) relative paths of user-cache; refuses a file that is neither, so nothing is kept by accident."""
    kept, dropped, unknown = [], [], []
    for rel in sorted(manifest['trees']['user-cache']['files']):
        if any(re.search(p, rel) for p in DROP): dropped.append(rel)
        elif any(re.search(p, rel) for p in KEEP): kept.append(rel)
        else: unknown.append(rel)
    if unknown: raise SystemExit(f'REFUSED: ws2 has files this seed has no rule for: {unknown}')
    if not any(r.endswith('.nx2recipe') for r in kept) or not any(r.endswith('prep_stores.txt') for r in kept):
        raise SystemExit('REFUSED: no recipe or no prep_stores.txt in ws2')
    if not any(re.search(r'/prep_[0-9a-f]{8}\.bin$', r) for r in kept): raise SystemExit('REFUSED: no store in ws2')
    return kept, dropped


def main(src, dst):
    src, dst = Path(src).expanduser(), Path(dst).expanduser()
    if dst.exists(): raise SystemExit(f'REFUSED: {dst} is there: never written over')
    manifest, info, total = warm_cache.check_copy(src)
    print(f'{src.name}: checked, {total["files"]} files, {warm_cache.human(total["bytes"])} (made {info.get("made")})')
    kept, dropped = plan(manifest)
    ut = manifest['trees']['user-cache']
    files = {r: ut['files'][r] for r in kept}
    dirs = sorted({str(Path(r).parent) for r in kept if '/' in r} | {'/'.join(r.split('/')[:i]) for r in kept for i in range(1, r.count('/'))})
    work = dst.with_name(dst.name + '.partial')
    if work.exists(): raise SystemExit(f'REFUSED: {work} is there from an earlier try: look, then remove it by hand')
    (work / 'user-cache').mkdir(parents=True)
    (work / 'cache' / 'radv').mkdir(parents=True)
    for d in sorted(dirs, key=lambda x: x.count('/')): (work / 'user-cache' / d).mkdir(exist_ok=True)
    sums = {'user-cache': {}, 'cache': {}}
    for rel in kept:
        shutil.copyfile(src / 'user-cache' / rel, work / 'user-cache' / rel)
        h = warm_cache.sha_file(work / 'user-cache' / rel)
        if h != manifest['sha256']['user-cache'][rel] or (work / 'user-cache' / rel).stat().st_size != files[rel]:
            raise SystemExit(f'REFUSED: {rel} did not copy as ws2 lists it')
        sums['user-cache'][rel] = h
    trees = {'user-cache': {'path': ut['path'], 'files': files, 'dirs': dirs},
             'cache': {'path': manifest['trees']['cache']['path'], 'files': {}, 'dirs': ['radv']}}
    (work / 'manifest.json').write_text(json.dumps({'trees': trees, 'sha256': sums}, indent=0))
    lines = [f'{sums[k][r]}  {k}/{r}' for k in sorted(sums) for r in sorted(sums[k])]
    (work / 'SHA256SUMS').write_text('\n'.join(lines) + '\n')
    new = dict(made=time.strftime('%Y-%m-%d %H:%M:%S'), digest={k: warm_cache.digest(t['files'], t['dirs']) for k, t in trees.items()},
               files=len(files), bytes=sum(files.values()), seconds=0,
               clean_seed=dict(source=src.name, source_made=info.get('made'), rule="batch D's amendment 5 (PR #53)",
                               kept=kept, dropped=dropped + [f'cache/{r}' for r in sorted(manifest['trees']['cache']['files'])]))
    (work / 'copy.json').write_text(json.dumps(new, indent=1))
    warm_cache.check_copy(work)
    os.rename(work, dst)
    print(f'{dst.name}: {len(kept)} files kept ({warm_cache.human(new["bytes"])}), {len(dropped)} user-cache files and '
          f'{len(manifest["trees"]["cache"]["files"])} driver-cache files dropped; cache/radv empty')
    for r in kept: print('  kept   ', r)
    for r in new['clean_seed']['dropped']: print('  dropped', r)
    print(f'Now: python3 -I auto-run-wait.py --check-warm-copy {dst}')


if __name__ == '__main__':
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
