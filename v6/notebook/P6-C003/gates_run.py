from gate_cash import *
from pathlib import Path
from estimates import ci, boot, wilson
import sys

SEEDS = range(64600,64640)
FAMS = [(32,2,'relu'),(64,3,'relu'),(64,2,'relu')]
CHECKS = (0,400,1200,3200)
METHODS = ['top1','top4','other','input','move','all','zero','shuffle','sign','cash','known']


def run(path,k):
    base = Path(path)/str(k)
    base.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        target = base/f'{seed}.npz'
        if target.exists():
            continue
        data = gifts(seed)
        v = [[effects(net,role,data) for i,net in train(seed,role,*FAMS[k],check=CHECKS)]
             for role in [0,1]]
        rows = {name:np.array([[j[q] for j in arm] for arm in v])
                for q,name in enumerate(['cost','quality','active'])}
        assert all(np.isfinite(z).all() for z in rows.values())
        tmp=target.with_suffix('.tmp.npz')
        np.savez_compressed(tmp,**rows)
        tmp.replace(target)
        print(k,seed,flush=True)


def read(path,k):
    def rec(seed):
        with np.load(Path(path)/str(k)/f'{seed}.npz') as f:
            return dict(f.items())
    rows = [rec(seed) for seed in SEEDS]
    return {name:np.stack([z[name] for z in rows]) for name in rows[0]}


def report(path):
    print(METHODS)
    for k,spec in enumerate(FAMS):
        d = read(path,k)
        loss = d['cost'].astype(float).mean(1)
        scores = d['quality'].astype(float).mean(1)
        print(spec,'price',loss.mean(0).round(4),'reads',scores.mean(0).round(4))
        for a,b in [(6,9),(2,1),(6,1),(6,0),(3,1),(4,1),(7,1),(8,1),(6,5),(5,9)]:
            diff = loss[:,-1,a]-loss[:,-1,b]
            print(METHODS[a],METHODS[b],ci(diff,.025 if (a,b) in [(6,9),(2,1)] else .05,4),
                  wilson(diff>0),boot(diff,alpha=.025).round(4))
        print('unit precise',ci(scores[:,-1,4]),'wrong',ci(scores[:,-1,3]),
              'sign',ci(scores[:,-1,0]),'price MAE',ci(scores[:,-1,6],digits=4))
        print('reliable both over 75%',wilson((d['quality'][:,:,-1,4]>.75).all(1)))


if __name__ == '__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
