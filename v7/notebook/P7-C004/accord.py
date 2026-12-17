"""Repeatability, decision gains and cross-school contrasts."""
from pathlib import Path
import sys
import numpy as np
from recurrence import bernoulli_bounds
from summary import table,interval,contrasts

# Keep scoring CPU-only.
from council import METHODS,ALT,REG,RUNS,METRICS


def read(work,n,ids):
    from pathlib import Path
    result,kept = [],[]
    for j in ids:
        with np.load(Path(work)/'paired'/str(n)/str(j)/'council.npz') as f:
            result.append(f['grade'])
            kept.extend(f['sizes'].tolist())
    return np.stack(result).astype(float),kept


def score(work):
    main, stages, tests, specificity = [],[],[],[]
    for n in (8,12):
        g,sizes = read(work,n,range(72,120))
        assert g.shape == (48,3,3,2,3,11,12)
        bs = bernoulli_bounds(len(g),44)
        for layer in range(3):
            for ix, runs in enumerate(RUNS):
                for r,reg in enumerate(REG):
                    raw = g[:,layer,ix,r,0]
                    for j,key in enumerate(METHODS):
                        d = raw[:,j]
                        a,b,c = np.moveaxis(d[:,:3],1,0)
                        hit = (a>=.75)&(b>=.75)&(c>=.8)
                        k = hit.sum()
                        lo,hi = bs[k]
                        label = dict(size=n, teacher=key, layer=layer+1, runs=runs, reg=reg)
                        if layer==2 and ix!=1 and r==1:
                            main.append(dict(**label, successes=k, n=len(g),low=lo,high=hi,
                                             pass80=int(lo>.8),board=a.mean(),move=b.mean(),
                                             agree=c.mean(),mismatch=(1-c).mean(),earn=d[:,3].mean(),
                                             earn_sd=d[:,3].std(ddof=1),
                                             min_examples=min(sizes),mean_examples=np.mean(sizes)))
                        stages.append(dict(**label, successes=k, joint_rate=k/len(g),
                                           board=a.mean(),move=b.mean(),agree=c.mean(),
                                           high_price=np.maximum(d[:,4],d[:,5]).mean(),
                                           low_price=np.minimum(d[:,4],d[:,5]).mean(),
                                           raw_distance=d[:,6].mean(),energy=d[:,7].mean(),
                                           **interval(d[:,3])))
                        for z,other in enumerate(ALT):
                            own = METHODS.index(other)
                            if own==j:
                                continue
                            x = g[:,layer,ix,r,z,j]
                            gap = .5*(d[:,:3]+raw[:,own,:3])-x[:,8:11]
                            specificity.append(dict(**label,rival=other,
                                                    board=gap[:,0].mean(),actions=gap[:,2].mean(),
                                                    pay_distance=x[:,11].mean(),
                                                    price=(d[:,3]-raw[:,own,3]).mean(),
                                                    **interval(gap[:,1])))
        def method(tag,code=-1):
            return g[:,2,code,1,0,METHODS.index(tag)]
        council,member = method('joint'),method('joint',0)
        advantage = .5*(council[:,1]+method('win')[:,1])-council[:,9]
        for name,values,m in [('consent',council[:,2]-member[:,2],.08),
                              ('balance',council[:,3]-method('balance')[:,3],.0005),
                              ('base',council[:,3]-method('untrained')[:,3],.0005),
                              ('same',advantage,.10)]:
            tests.append((name+str(n),values,'>',m))
    contrasts(work,'accord',tests,True)
    table(work,'accord_fixed',main)
    table(work,'accord_grid',stages)
    table(work,'specificity',specificity)


if __name__=='__main__':
    score(sys.argv[1])
