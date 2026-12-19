"""Rank every binary explanation compatible with all the successful orders."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from clinic import paths, observe
from river import law
from support import grade,table,save_means,stamp

SIGN=1.-2*(np.arange(1<<15)[:,None]>>np.arange(16)&1)
NEAR=np.minimum((SIGN<0).sum(1),(SIGN>0).sum(1))
ALL=(np.arange(16)[:,None]>>np.arange(4))&1
A=1.-2*ALL
KERNEL=1.+A@A.T


def pairs(h,orders,rng):
    # Only situation identity and the order on each bank are supplied here.
    ids=orders@(1<<np.arange(4))
    group=np.array([rng.permutation(np.flatnonzero(ids==i)) for i in range(16)])
    assert group.shape==(16,2)
    return (h[group[:,0]]-h[group[:,1]])*.5,group


def scores(q):
    scaled=q@q.T
    norm=max(1e-12,16*np.trace(scaled))
    def solve(x):
        return ((SIGN@x)*SIGN).sum(1)/norm
    return solve(scaled*KERNEL),solve(scaled)


def reverse(x):
    # rank positions modulo global reversal of food names
    c=int((x<0)@(1<<np.arange(16)))
    return min(c,65535-c)


def report(scores,truth):
    win=np.argmax(scores)
    truth_index=reverse(truth)
    hit=SIGN@truth
    distance=(16-abs(hit))/2
    best=scores[truth_index]
    return dict(exact=int(truth_index==win),rank=int(1+(scores>best+1e-11).sum()),
                dist=distance[win]/16,score=best,other=scores[distance>0].max(),
                gap=best-scores[distance>0].max(),far_gap=best-scores[distance>=4].max())


def test(pair):
    path,reps=pair
    style,head,width,k,block,domain,mass,feed,step=path.stem.split('_')
    assert int(k)==4
    f,order,world=law(4,style)
    params=dict(np.load(path))
    n=len(params.pop('batch_acc'))
    rows=[]
    for lane in range(n):
        p={key:v[lane].astype(float) for key,v in params.items()}
        rng=np.random.default_rng([int(block),lane,915])
        h=observe(p,paths(f,rng,reps))
        q,g=pairs(h.mean(1),order,rng)
        full,individual=scores(q)
        truth=1.-2*world[g[:,0],0]
        r=report(full,truth)
        rows.append(dict(style=style,head=head,width=int(width),step=int(step),lane=lane,
                         block=int(block),**r,**{'single_'+k:v for k,v in report(individual,truth).items()}))
    return rows


def sweep(out,files,reps=12,workers=8):
    with ProcessPoolExecutor(workers) as pool:
        rr=sum(list(pool.map(test,[(x,reps) for x in sorted(files)])),[])
    save_means(out,'orientation',rr,['style','head','width','step'],omit=['lane','block'])
    table(out/'scratch','orientation_rows',rr)
    return rr


if __name__=='__main__':
    import sys
    src=Path(sys.argv[1])
    sweep(src,(src/'scratch').glob(sys.argv[2]))
