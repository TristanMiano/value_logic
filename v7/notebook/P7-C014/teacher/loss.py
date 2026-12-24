"""P7-C014. Real costs of a lossy common lesson. Run python -B loss.py OUT 2."""
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
from pathlib import Path
from math import comb
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment
from ties import fresh,chain
from regatta import A,MENUS,dump,interval,top,generator

N,H=192,60
PAIRS=comb(A,2)
STEPS=(16,128,1024)
NAMES=('win','lose','raw','none','fast','cycle','trained')
CIRCLES=np.array([[0,*p] for p in permutations(range(1,A))])
FOLLOWS=np.take_along_axis(np.roll(CIRCLES,-1,axis=1),CIRCLES.argsort(1),axis=1)
assert len(np.unique(FOLLOWS,axis=0))==120
assert np.array_equal(FOLLOWS[0],np.roll(np.arange(A),-1))


def discarded(win,symbols):
    # Edges joining a set to itself mean dropping the set. Every other
    # incoming edge to a set earns its probability mass in tide counts.
    w,mass=np.unique(win,axis=0,return_counts=True)
    k=len(w)
    weight=np.zeros((k+symbols,k+symbols),int)
    order=(w[:,None,:]<=w[None,:,:]).all(-1)
    weight[:k,:k]=np.where(order,mass[None,:],-len(win))
    np.fill_diagonal(weight,0)
    weight[k:,:k]=mass
    i,j=linear_sum_assignment(weight,maximize=True)
    assert (weight[i,j]>=0).all()
    return len(win)-weight[i,j].sum()


def code(win):
    mixed=(win.max(1)!=win.min(1))
    ok=(win[:,None,:]>win[:,FOLLOWS])|(~mixed[:,None,None])
    ok=ok.transpose(1,0,2)
    assert ok.any(-1).all()
    start=ok.argmax(-1)
    # Directed edge with largest drop. Uniform tides use lowest first endpoint.
    simple=start[0]
    members=np.eye(A,dtype=int)[start]
    k=win.sum(1)
    constant=k*(k-1)//2
    score=np.full(len(start),H*PAIRS+1)
    for r in range(H*PAIRS+2):
        count=members.transpose(0,2,1)@win
        rank=(-count).argsort(axis=2,kind='stable').argsort(axis=2)
        # Same pair loss for either sign. Each winning boat contributes
        # its rank minus the number of other winning boats above it.
        inversions=(win@rank.transpose(0,2,1))-constant[None,:,None]
        assert inversions.min()>=0
        cost=np.where(ok,inversions,PAIRS+1)
        new=cost.argmin(-1)
        best=cost.min(-1).sum(axis=1)
        assert np.all(best<=score)
        if np.array_equal(best,score):
            break
        score=best
        members=np.eye(A,dtype=int)[new]
    else:
        raise RuntimeError('No convergence')
    t=best.argmin()
    msg=new[t]
    assert np.array_equal(win[np.arange(H),msg],win.max(1))
    assert np.array_equal(win[np.arange(H),FOLLOWS[t,msg]],win.min(1))
    return simple,msg,best[t],r+1


def use(win,labels,wts,order):
    # Raw labels get a separate row per tide. Vacant rows supply no evidence.
    row=np.eye(H,dtype=int)[labels]
    observed=row.transpose(0,2,1)@(win*wts[:,None])
    award=np.einsum('ith,ihj->itj',row,observed)
    value=[]
    for g in MENUS:
        priority=np.argsort(np.argsort(order)[g],axis=1)
        menu=np.take_along_axis(g,priority,axis=1)
        chosen=menu[np.arange(len(g)),award[...,menu].argmax(-1)]
        profit=win[np.arange(H)[:,None],chosen]
        possible=win[:,menu].max(axis=2)
        gap=possible-profit
        assert gap.min()>=0
        value.append(gap.mean(axis=(1,2)))
    return np.array(value)


def episode(i):
    # Same law as ties.py, disjoint river and buyer histories.
    win,_,_,order=fresh(1000+i)
    # Regenerate path speeds to avoid storing a second version of the river.
    from regatta import W,boats,weather
    rng=generator(91,1000+i)
    chart=rng.integers(0,4,(144,W))
    path=boats(chart+weather(A+1,144,4,rng))
    ticks=(weather(H,144,4,rng)[:,np.arange(144),path]+chart[np.arange(144),path]).sum(-1)
    assert np.array_equal(win,ticks[:,:A]>ticks[:,A,None])
    simple,trained,cost,turns=code(win)
    labels=np.stack((top(win,order),top(-win,order),np.arange(H),np.zeros(H,int),
                     top(ticks[:,:A],order),simple,trained))
    drop=discarded(win,A)
    assert (chain(win)[0]<=A)==(drop==0)
    assert drop<=cost
    rows=[]
    for s in (0,1):
        reward=1-win if s else win
        rng=generator(97,i,s)
        hist=rng.integers(H,size=STEPS[-1])
        private=rng.permutation(A)
        cohort=[use(reward,labels,np.ones(H,int),private)]
        for n in STEPS:
            sample=np.bincount(hist[:n],minlength=H)
            cohort.append(use(reward,labels,sample,private))
        rows.append(cohort)
    a,b=np.array(rows)
    assert np.array_equal(a[0,0],b[0,0])
    assert np.isclose(a[0,0,-1],cost/(H*PAIRS))
    assert np.allclose(a[0,2,-2:],0) and np.allclose(b[0,2,-2:],0)
    v=(a+b)/2
    tests=[drop==0,drop/(H*PAIRS),v[0,0,-1],v[0,0,-2]-v[0,0,-1],
           v[1,0,2]-v[1,0,-1],v[2,0,2]-v[2,0,-1],v[3,0,-1]-v[3,0,2],
           v[2,1,-2]-v[2,1,-1]]
    return tests,rows,[drop,cost,turns]


def main(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    assert 1<=jobs<=3
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        x,s,stats=map(np.stack,zip(*pool.map(episode,range(N))))
    tests=[]
    for j,margin in enumerate([.10,.010,.015,.015,.015,0.,.004,.005]):
        y=x[:,j]
        lo,hi=interval(y,jobs=8,binary=(j==0))
        ok=hi<margin if j<3 else lo>margin
        tests.append([j+1,y.mean(),lo,hi,margin,int(ok)])
        print(*tests[-1])
    dump(dest/'loss_tests.csv','test mean lo hi margin pass',tests)
    dump(dest/'loss.csv','pupil trials boats '+' '.join(NAMES),
         [[p,n,k,*row] for p,block in zip(('win','lose'),s.mean(0))
          for n,b in zip((0,*STEPS),block) for k,row in zip((2,3,A),b)])
    dump(dest/'loss_cases.csv','river dropped errors rounds '+' '.join('t'+str(j+1) for j in range(8)),
         [[1000+i,*item,*row] for i,(item,row) in enumerate(zip(stats,x))])


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
