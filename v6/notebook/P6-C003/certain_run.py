from certain_panel import *
from pathlib import Path
import sys

def run(folder,idx):
    arm=ARMS[idx]
    base=Path(folder)/arm
    base.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        path=base/f'{seed}.npz'
        if path.exists():
            continue
        ex=panel(seed)
        values=[evaluate(model,ex,arm) for step,model in learn(seed,arm)]
        arr=[np.stack(v) for v in zip(*values)]
        assert all(np.isfinite(v).all() for v in arr)
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,*arr)
        tmp.replace(path)
        print(arm,seed,flush=True)


def files(folder,arm):
    out=[]
    for seed in SEEDS:
        with np.load(Path(folder)/arm/f'{seed}.npz') as f:
            out.append([f[f'arr_{i}'] for i in range(3)])
    return [np.stack(v) for v in zip(*out)]


def report(folder):
    z=[files(folder,a) for a in ARMS]
    m,t,s=[np.stack(v) for v in zip(*z)]
    print(WORDS,METRICS,CROSS,SMALL)
    print('both signals averaged')
    for i,a in enumerate(ARMS):
        print(a,m[i,:,-1].mean((0,2)).round(4))
        print('cross',t[i].mean(0).round(4))
        print('small',s[i,:,-1].mean(0).round(4))
        print('all price answers, by signal',m[i,:,-1,:,:,1].mean(0).round(4))
        print('over .9 simultaneous', (t[i,:,-1]>.9).sum(0))
    current=t[:,:,-1]
    primary=[current[1,:,0]-current[0,:,0],
             current[1,:,1]-current[0,:,1],
             current[3,:,1]-current[1,:,1],
             current[3,:,3]-.5,
             m[4,:,-1,2,:,1].mean(1)-m[1,:,-1,2,:,1].mean(1),
             s[0,:,-1,3,1]-s[1,:,-1,3,1]]
    for j,v in enumerate(primary):
        print('test',j+1,ci(v,.05/6,5),boot(v,alpha=.05/6).round(5),wilson(v>0))
    return m,t,s

if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
