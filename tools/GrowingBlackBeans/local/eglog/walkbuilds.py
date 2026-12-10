import re,sys,statistics as st
sys.path.insert(0,'~/Desktop/work/gbb-tools/stk')
import stk_score as S
P='~/Desktop/work/EglantinePS5-package/'
RT=re.compile(r'^\[\s*([\d.]+)\].*Runtime pipelines in the last 10 s: (\d+) built, ([\d.]+) ms on the GPU thread \(new (\d+), on disk (\d+), evicted (\d+), mesh (\d+)\)')
COMP=re.compile(r'^\[\s*([\d.]+)\].*Compute pipeline built.* in ([\d.]+) ms')
def run(path,win):
    e=open(path+'/eden_log.txt',errors='replace').read().splitlines(); s=open(path+'/stderr.log',errors='replace').read().splitlines()
    g=None
    for l in e[:3000]:
        m=S.GUEST_START_RE.match(l)
        if m: g=float(m.group(1)); break
    marks={}; done=None
    for l in s:
        m=S.MARK_RE.search(l)
        if m:
            t=float(m.group(3))+(g or 0)
            if m.group(2) and m.group(1)!='wait_skipped': marks.setdefault(int(m.group(2)),t)
            if m.group(1)=='script_done': done=t
    tot=0;ms=0;wb=0;wms=0
    a=marks.get(win[0]); b=marks.get(win[1])
    for l in e:
        m=RT.match(l)
        if not m: continue
        t=float(m.group(1))
        if done and t>done+10: break
        n=int(m.group(2)); x=float(m.group(3)); tot+=n; ms+=x
        if a and b and t>a+win[2] and t-10<b: wb+=n; wms+=x
    return tot,ms,wb,wms,(b-a-win[2]) if a and b else None
R={'field':([P+'sessions/2026-11-17/runs/runFC%d'%i for i in (2,3,4,5)],[P+'runWF%d'%i for i in (2,3,4,5)],(46,92,8)),
   'village':([P+'sessions/2026-11-18/runs/runLV%d'%i for i in (2,3,4,6)],[P+'runWV%d'%i for i in (2,3,4,5)],(43,49,8))}
for k,(c,w,win) in R.items():
    for lab,runs in (('cold',c),('warm',w)):
        rows=[run(p,win) for p in runs]
        print(k,lab,' | '.join(f"{p.split('/')[-1]}: run {r[0]} built/{r[1]/1000:.1f}s, window {r[2]} built/{r[3]/1000:.1f}s over {r[4]:.0f}s" for p,r in zip(runs,rows)))
