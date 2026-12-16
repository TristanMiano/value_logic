"""Per-image paired inference averaged over separate fitted judges."""
import numpy as np
from verdict import ARMS,SEEDS,RULES,Path,sys,TIMES
from estimates import ci,boot


def compiled(folder,part):
    d=Path(folder)/part
    def read(path):
        with np.load(path,allow_pickle=False) as f:
            return f['p'],f['t']
    with np.load(d/'rules.npz',allow_pickle=False) as f:
        pair,triple=f['p'],f['t']
        print(part,pair.shape[1],triple.shape[1],f['support'])
    answer={rule:(p,t) for rule,p,t in zip(RULES,pair,triple)}
    for k in ARMS:
        allrows=[read(d/f'{k}{seed}.npz') for seed in SEEDS]
        answer[k]=tuple(np.stack(z) for z in zip(*allrows))
    return answer


def values(records,key,m=0,j=0,step=-1):
    a=records[key][m]
    return a[:,step,:,j].mean(0) if key in ARMS else a[:,j]


def report(folder,part):
    records=compiled(folder,part)
    for k in RULES+ARMS:
        p,t=records[k]
        times=[]
        if k in ARMS:
            times=[p[:,i,:,0].mean() for i in range(len(TIMES))]
            seed=p[:,-1,:,0].mean(1)
            times.extend([seed.min(),seed.max()])
            p=p[:,-1].mean(0)
            t=t[:,-1].mean(0)
        print(k,'pair',p.mean(0).round(5),'trio',t.mean(0).round(5),np.round(times,5))
    s=lambda name='worth',m=0,step=-1:values(records,name,m,0,step)
    tests=[]
    for m in [0,1]:
        for k,extra in [('random',-.05),('fast',0),('bench',.025)]:
            tests.append(s('worth',m)-s(k,m)+extra)
    tests.extend([s()-s(k) for k in ['norm','predict','blind']])
    tests.append(s()-s(step=1))
    for j,z in enumerate(tests):
        print(j+1,ci(z,.005,5),boot(z,alpha=.005,size=10000).round(5))


if __name__=='__main__':
    report(*sys.argv[1:])
