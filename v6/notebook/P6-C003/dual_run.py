from pathlib import Path
import sys
from dual_panel import *
from estimates import ci, boot, wilson

SEEDS=range(70200,70240)

def run(folder,role,stride=1,offset=0):
    root=Path(folder)/NAMES[role]
    root.mkdir(parents=True,exist_ok=True)
    for s in SEEDS[offset::stride]:
        path=root/f'{s}.npz'
        if path.exists():
            continue
        data=panel(s)
        values=[evaluate(model,data,role) for _,model in fit(s,role)]
        arrays=[np.stack(a) for a in zip(*values)]
        assert all(np.isfinite(a).all() for a in arrays)
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,*arrays)
        tmp.replace(path)
        print(role,s,flush=True)


def files(folder,role):
    out=[]
    for s in SEEDS:
        with np.load(Path(folder)/NAMES[role]/f'{s}.npz') as a:
            out.append([a[f'arr_{k}'] for k in range(3)])
    return [np.stack(a) for a in zip(*out)]


def report(folder):
    print(METRICS,PROBES,EQUAL)
    z=[files(folder,r) for r in range(len(NAMES))]
    m,d,c=[np.stack(v) for v in zip(*z)]
    print(LABELS)
    for r in range(len(NAMES)):
        print(NAMES[r],m[r,:,-1].mean(0).round(5))
        print('reads',d[r,:,-1].mean(0).round(5))
        print('cross',c[r,:,-1].mean(0).round(5))
        print('trajectory on one, mixed, cash, two prices, certificate, joint change')
        print(np.stack([m[r,:,:,1,0],m[r,:,:,3,0],m[r,:,:,3,1],d[r,:,:,0,0],
              m[r,:,:,8,2],c[r,:,:,6]],-1).mean(0).round(5))
        print('within 1 percent, within 1 cent',
              (m[r,:,-1,:,0]<=.01).sum(0),(m[r,:,-1,:,1]<=1).sum(0))
    tests=[d[SPLIT,:,-1,0,3]-d[SPLIT,:,-1,0,0],
           d[JOINT,:,-1,0,4]-d[SPLIT,:,-1,0,4],
           m[SPLIT,:,1,3,1]-m[SPLIT,:,-1,3,1],
           m[SPLIT,:,-1,3,1]-m[PAIRS,:,-1,3,1],
           c[SPLIT,:,-1,6]-c[SPLIT,:,1,6],
           m[SPLIT,:,-1,8,2]-.5]
    for i,a in enumerate(tests):
        print('test',i+1,ci(a,.05/6,5),boot(a,alpha=.05/6).round(5),wilson(a>0))
    return m,d,c


if __name__=='__main__':
    if len(sys.argv)==2:
        report(sys.argv[1])
    else:
        run(sys.argv[1],*map(int,sys.argv[2:]))
