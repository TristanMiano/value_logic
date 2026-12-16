"""Switch off the supply, restore founders, or restart afresh.
P7-C003, Codex (GPT-6)."""
from pathlib import Path
import numpy as np
from numba import njit,prange,set_num_threads,get_num_threads
from measure import table,interval
from ranking import contest
from archive import vary
import sys


@njit
def evolve(x,base,chance,seed):
    np.random.seed(seed)
    n=len(x)
    track=np.zeros((3,6))
    y=x.copy()
    for t in range(4096):
        for j in range(n):
            k=contest(x,.2,0.,base,False,False,1.)
            y[j]=vary(x[k],chance,.12)
        x,y=y,x
        if t<512 or t>=3584 or t==2047:
            i=0 if t<512 else (1 if t<3584 else 2)
            row=np.array([x.mean(),x.std(),(x*x).mean()/4.,(x==0.).mean(),
                         (x>.1).mean(),(x<-.1).mean()])
            track[i]+=row if i==1 else row/512.
        if chance==0. and t>511 and x.max()==x.min():
            if t<2047:
                track[1]=row_value(x[0])
            if t<3584:
                track[2]=row_value(x[0])
                break
    return x,track


@njit
def row_value(b):
    return np.array([b,0.,b*b/4.,1. if b==0 else 0.,1. if b>.1 else 0.,
                     1. if b<-.1 else 0.])


@njit(parallel=True)
def branches(base,seed,n,groups):
    points=np.empty((groups,5,3,6))
    for group in prange(groups):
        ix=seed+100*group
        current,points0=evolve(np.zeros(n),base,.04,ix)
        points[group,0]=points0
        for k in range(4):
            x=current.copy()
            if k==3:
                x[:]=0.
            if k==2:
                x[:n//2]=0.
            _,record=evolve(x,base,.04 if k in (0,3) else 0.,ix+k+1)
            points[group,k+1]=record
    return points


def run(work):
    set_num_threads(min(get_num_threads(),6))
    rows=[]
    vectors=[]
    for label,base,seed in [('raw',0.,351638),('center',.5,451638)]:
        P=branches(base,seed,256,96)
        print(label,flush=True)
        vectors.append(P[:,:,-1,:])
        for i,mode in enumerate(('pre','continue','stop','restore','restart')):
            for j,age in enumerate(('early','mid','late')):
                p=P[:,i,j,:]
                rows.append(dict(rule=label,mode=mode,when=age,
                    **dict(zip(('b','spread','price','old','help','oppose'),p.mean(axis=0))),
                    between=p[:,0].std(),fixed=(p[:,1]<1.e-10).mean()))
    table(work,'standing',rows)
    raw,center=vectors
    tests=[('undo',raw[:,1,0]-raw[:,3,0],'>',.05),
           ('retain',center[:,3,0],'>',.11),
           ('again',raw[:,4,0]-raw[:,1,0],'within',.05),
           ('loss',raw[:,1,1]-raw[:,2,1],'>',.04)]
    rows=[]
    for tag,x,way,goal in tests:
        z=interval(x,4)
        ok=max(abs(z['lower']),abs(z['upper']))<goal if way=='within' else z['lower']>goal
        rows.append(dict(test=tag,**z,relation=way,threshold=goal,cleared=int(ok)))
    table(work,'standing_tests',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
