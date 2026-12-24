"""P7-C014. Personal optimality, teaching value, and the freedom in ties.
Run python -B ties.py OUT 2 using a single BLAS thread per worker.
"""
from concurrent.futures import ProcessPoolExecutor
from itertools import product, combinations
from math import comb
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linear_sum_assignment

from regatta import (A,T,W,MENUS,gross,pooled,top,generator,weather,boats,
                     recommend,interval,dump,mixtures,discover)

N=256
DEPTHS=(12,24,60)
ALL=1<<T
BIT=2**np.arange(T)
SETS=(np.arange(ALL)[:,None]&BIT!=0).astype(float)
CARD=SETS.sum(1).astype(int)
# Expected maximum on all equally likely legal menus, then equal weight
# over menu sizes and over the pupil goals.
WEIGHT=np.mean([[comb(i,k-1)/comb(A,k) for i in range(A)] for k in (2,3,A)],axis=0)
assert np.isclose(WEIGHT.sum(),1.)
# All ways of splitting a set of tides into this label and the earlier labels.
DEST=np.repeat(np.arange(ALL),2**CARD)
def splits():
    pieces=[]
    for mask in range(ALL):
        s=mask
        while True:
            pieces.append(s)
            if not s:
                break
            s=(s-1)&mask
    return np.array(pieces)
PART=splits()
REST=DEST^PART
assert len(REST)==3**T and np.all(REST&PART==0)

NAMES=['win','lose','random','cycle','fast','chosen','full']
LAYERS=['width','six','win','lose','both','restricted','min_code','distinct']


def size(g):
    i,j=linear_sum_assignment(g, maximize=True)
    return int(g[i,j].sum())


def chain(win):
    # Delete constant tides and duplicates from the matching instance.
    words=np.unique(win,axis=0).astype(bool)
    w=words[words.any(1)&~words.all(1)]
    m=len(w)
    if not m:
        return [1,1,1,1,1,0,1,len(words)]
    # Order from smaller winner set to strictly larger.
    below=(~w[:,None,:] | w[None,:,:]).all(-1)&~np.eye(m,dtype=bool)
    width=m-size(below)
    up=size(np.vstack((below,w.T)))==m
    down=size(np.hstack((below,~w)))==m
    allow=np.block([[below,~w],[w.T,np.ones((A,A),bool)]])
    score=allow.astype(int)*(m+A+1)
    score[:m,:m]+=below
    i,j=linear_sum_assignment(score,maximize=True)
    assert np.array_equal(i,np.arange(m+A))
    both=allow[i,j].all()
    assert both==(up and down)
    if both:
        assigned=[]
        used=0
        for a,seed in enumerate(j[m:]):
            if seed>=m:
                continue
            path=[]
            u=seed
            while u<m:
                path.append(u)
                u=j[u]
            b=u-m
            assert w[path,a].all() and (~w[path,b]).all()
            assert (w[path][:-1]<=w[path][1:]).all()
            assigned+=path
            used+=1
        assert sorted(assigned)==list(range(m)) and used==width and width<=A
    return [width,width<=A,up,down,both,(width<=A) and not both,
            width if both else 0,len(words)]


def utilities(pupil):
    # One value per potential named cell including the empty one.
    x=SETS@pupil.transpose(1,0,2).reshape(T,-1)
    z=x.reshape(ALL,len(pupil),A)
    scalar=(np.sort(z,axis=-1).mean(axis=1)@WEIGHT)/T
    # Exact permutation comparator. Each size-g cell is a uniform g-subset.
    given=np.bincount(CARD,weights=scalar)/np.bincount(CARD)
    return scalar,given


def bounds(v,eligible,replay=False):
    # Assign a disjoint allowed subset of tides to each label.
    # Polarity -1 finds the smallest teaching value by maximizing its negative.
    previous=np.full((ALL,2),-np.inf)
    previous[0]=0.
    signs=np.array([-1,1])
    best=[previous]
    for ok in BIT@eligible:
        include=(PART&ok)==PART
        entries=PART[include]
        remain=REST[include]
        begin=np.where(entries==0)[0]
        start=np.r_[0,begin[:-1]+1]
        assert len(start)==ALL
        block=previous[remain]+v[entries,None]*signs
        previous=np.maximum.reduceat(block,start,axis=0)
        best.append(previous)
    result=previous[-1]*signs-v[-1]
    if replay:
        for z,sgn in enumerate(signs):
            left=ALL-1
            label=np.full(T,-1)
            for a in range(A-1,-1,-1):
                legal=(BIT@eligible[:,a])&left
                for mask in range(legal,-1,-1):
                    if legal&mask!=mask:
                        continue
                    if (best[a][left^mask,z]+sgn*v[mask])==best[a+1][left,z]:
                        label[(mask&BIT)!=0]=a
                        left^=mask
                        break
            assert left==0 and (label>=0).all() and eligible[np.arange(T),label].all()
            assert np.isclose(result[z],v[groups(label)].sum()-v[-1])
    return result


def groups(label):
    return np.bincount(label,weights=BIT,minlength=A).astype(int)


def cycle(win):
    mixed=win.any(1)&~win.all(1)
    edge=(win==1)&(np.roll(win,-1,axis=1)==0)
    sender=edge.argmax(axis=1)
    assert np.array_equal(edge.any(axis=1),mixed)
    assert (win[np.arange(T),sender]==win.max(axis=1)).all()
    assert (win[np.arange(T),(sender+1)%A]==win.min(axis=1)).all()
    return sender


def fresh(i):
    rng=generator(91,i)
    L=144
    chart=rng.integers(0,4,(L,W))
    path=boats(chart+weather(A+1,L,4,rng))
    local=weather(DEPTHS[-1],L,4,rng)[:,np.arange(L),path]
    ticks=local+chart[np.arange(L),path]
    total=ticks.sum(-1)
    whole=(total[:,:A]>total[:,A,None]).astype(int)
    win=whole[:T]
    raw=total[:T,:A]
    rank=(raw[:,:,None]>raw[:,None,:]).sum(-1)
    cargo=rng.integers(0,2,(T,L,W))[:,np.arange(L),path[:A]].sum(-1)
    calm=(local[:T,:A]>-4).sum(-1)
    first=ticks[:T,:A,:L//3].sum(-1)
    pupil=np.stack((win,1-win,rank/(A-1),1-rank/(A-1),cargo/L,1-cargo/L,calm/L,1-calm/L))
    feat=np.stack((win,raw,rank,cargo,calm,first))
    return whole,pupil,feat,rng.permutation(A)


def river(i):
    whole,pupil,feat,order=fresh(i)
    strata=np.array([chain(whole[:t]) for t in DEPTHS]).astype(float)
    win=whole[:T]
    w=(win==win.max(axis=1,keepdims=True))
    loss=(win==win.min(axis=1,keepdims=True))
    ordinary=top(win,order)
    speed=top(feat[1],order)
    neutral=generator(92,i).random(win.shape)
    rand=np.where(w,neutral,-1).argmax(-1)
    chosen=recommend(feat,order,mixtures()[35:36])[0]
    labels=np.stack([ordinary,top(-win,order),rand,cycle(win),speed,chosen,np.arange(T)])
    assert w[np.arange(T),speed].all() and w[np.arange(T),rand].all()
    actual=gross(pupil,labels,MENUS)
    scores=pooled(actual)
    assert np.allclose(actual[-1][:2,3],actual[-1][:2,-1])
    assert np.allclose(actual[1].mean(axis=(0,2)),1.5*actual[0].mean(axis=(0,2)))
    v,mean=utilities(pupil)
    freq=[]
    for tag,label in enumerate(labels):
        parts=groups(label)
        assert np.isclose(v[parts].sum()-v[-1],scores[tag])
        placebo=mean[CARD[parts]].sum()-v[-1]
        freq.append([scores[tag],placebo,scores[tag]-placebo,
                     np.count_nonzero(parts),actual[-1][0,tag,0],actual[-1][1,tag,0]])
    pair=np.array(freq)
    lo,hi=bounds(v,w,True)
    bad,good=bounds(v,loss,True)
    assert min(scores[[0,2,3,4]])>=lo-1e-10 and max(scores[[0,2,3,4]])<=hi+1e-10
    assert min(scores[[1,3]])>=bad-1e-10 and max(scores[[1,3]])<=good+1e-10
    assert max(hi,good)<=scores[-1]+1e-10
    tests=[hi-lo,hi-scores[4],scores[-1]-hi,good-scores[0],scores[2]-scores[0],
           pair[4,2]-pair[0,2]-.5*(scores[4]-scores[0]),pair[3,5]-pair[0,5],
           strata[0,4],strata[1,1],strata[0,5]]
    return tests,pair,strata,[lo,hi,bad,good]


def small():
    # Check a small optimization by enumeration and a separating example by hand.
    v=np.arange(ALL)**2/ALL**2
    ok=np.zeros((T,A),bool)
    ok[:4,:3]=True
    ok[4:,3]=True
    direct=np.array([v[groups(np.array(list(p)+[3]*(T-4)))].sum()-v[-1]
                     for p in product(range(3),repeat=4)])
    assert np.allclose(bounds(v,ok,True),[direct.min(),direct.max()])
    sets=np.array(list(combinations(range(4),2)))
    mixed=np.array([[int(b in s) for b in range(A)] for s in sets])
    assert chain(mixed)[:6]==[6,True,False,True,False,True]


def main(dest,jobs):
    assert 1<=jobs<=3
    dest.mkdir(parents=True,exist_ok=True)
    small()
    assert discover()[2]==35
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        x,p,s,b=map(np.stack,zip(*pool.map(river,range(N))))
    bounds0=[.040,.005,.005,.020,.010,0.,.015,.40,.35,.15]
    checks=[]
    for j,limit in enumerate(bounds0):
        y=x[:,j]
        low,high=interval(y,binary=(j>=7))
        ok=low>limit if j<8 else high<limit
        checks.append([j+1,y.mean(),low,high,limit,int(ok)])
        print(*checks[-1])
    dump(dest/'tie_tests.csv','test mean lo hi margin pass',checks)
    dump(dest/'tie_pilots.csv','pilot score shuffled excess labels win lose',
         [[s,*r] for s,r in zip(NAMES,p.mean(axis=0))])
    dump(dest/'tie_cases.csv','river win_min win_max lose_min lose_max '+
         ' '.join('t'+str(j+1) for j in range(x.shape[1])),
         [[i,*row,*y] for i,(row,y) in enumerate(zip(b,x))])
    dump(dest/'width.csv','tides '+' '.join(LAYERS),
         [[age,*row] for age,row in zip(DEPTHS,s.mean(axis=0))])
    dump(dest/'chain.csv','river tides '+' '.join(LAYERS),
         [[i,age,*a.astype(int)] for i,r in enumerate(s) for age,a in zip(DEPTHS,r)])


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
