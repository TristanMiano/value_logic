"""Teaching schools choose goals for collections of downstream clients."""
from run import submit,problem,write,location,perf_counter
from pathlib import Path
from functools import lru_cache
import argparse
import numpy as np
from panel import read,NAMES,EXAM,C,SPLIT

def market(v,all_controls):
    base=range(C) if all_controls else (0,)
    free=v[list(base)].argmax(0)
    f=v[free,np.arange(len(free))]
    net=np.maximum(v[C:]-f,0)
    benefit=np.maximum(net[:,None,:],net[None,:,:]).mean(-1)
    best=benefit.max(1)
    eq=(benefit==best[:,None]) & (benefit==best[None,:])
    rivals=np.argsort(-benefit.diagonal(),kind="stable")[:2]
    one=tuple(rivals[:1])
    pair=np.unravel_index(benefit.argmax(),benefit.shape)
    worst=np.unravel_index(np.argmin(np.where(eq,benefit,np.inf)),benefit.shape)
    assert eq[pair] and eq[worst]
    def route(ids):
        ix=np.array([*base,*(j+C for j in ids)])
        return ix[v[ix].argmax(0)]
    routes=np.array([route(s) for s in ((),one,pair,rivals,worst)])
    metrics=[benefit[one[0],one[0]],benefit[pair],benefit[tuple(rivals)],benefit[worst]]
    return routes,metrics,(eq & np.triu(eq)).sum(),(one,pair,rivals,worst)


HERE=Path(__file__).resolve().parent
OUT=HERE/"schools.npz"
BLOCKS=range(2600,2632)


def plan(verbose=False):
    d=read()
    for i,g in enumerate(NAMES):
        cases=[]
        for flag in [False,True]:
            v=d["cash"][:SPLIT,i,:,:7].mean(0)
            routes,metrics,n,ids=market(v,flag)
            cases.append(routes)
            gain=v[routes,np.arange(7)].mean(-1)
            assert np.allclose(gain[1:]-gain[0],metrics,rtol=0,atol=2e-15)
            if verbose:
                labels=[[str(d['names'][i,j+C]) for j in a] for a in ids]
                print(g,flag,np.round(metrics,7),n,labels,routes[2])
        yield g,np.stack(cases)


@lru_cache(maxsize=1)
def paths():
    return dict(plan())


def compute(folder,name,block):
    from trial import Exam,features,teachers,fitnet
    t=perf_counter()
    g=problem(name)
    route=paths()[name]
    exam=Exam(g,block)
    x=dict(enumerate(features(g,block)))
    axes=sorted(set((i-C)//2 for i in route.ravel() if i>=C))
    if axes:
        ids=np.ravel([[2*a,2*a+1] for a in axes])
        labels=g.scatter(g.solve(teachers(g)[0][:,ids])[0])
        for ix,F,_,_,_ in fitnet(g.raw,labels,g.legal,exam.train,block,chunk=16):
            x.update(zip(C+ids[ix],F))
    pay=np.full((2,133,7),np.nan)
    for j in np.unique(route):
        for b,n in enumerate((128,32)):
            pay[b,j]=exam.run(x[j],n=n)[0].reshape(len(EXAM),48)[:7].mean(1)
    result=pay[:,route,np.arange(7)]
    assert result.shape==(2,2,5,7) and np.isfinite(result).all()
    write(location(folder,name,block),dict(cash=result,route=route))
    return perf_counter()-t


def collect(folder,out):
    scores=[]
    for b in BLOCKS:
        v=[]
        for g in NAMES:
            with np.load(location(folder,g,b),allow_pickle=False) as d:
                assert np.array_equal(d['route'],paths()[g])
                v.append(d['cash'])
        scores.append(v)
    write(out,dict(cash=np.array(scores),route=np.stack(list(paths().values())),
                   games=np.array(NAMES),blocks=np.array(list(BLOCKS))))


def report(out):
    from report import trip,tab
    routes=np.stack(list(dict(plan(True)).values()))
    with np.load(out,allow_pickle=False) as d:
        assert np.array_equal(routes,d['route']) and tuple(d['games'])==NAMES
        assert tuple(d['blocks'])==tuple(BLOCKS)
        y=d["cash"]
    assert y.shape==(32,8,2,2,5,7) and np.isfinite(y).all()
    z=y.mean(-1)
    for i,n in enumerate((128,32)):
        for j in range(2):
            print("positions",n,"free menu",1+4*j)
            for p,q in [(1,0),(2,0),(2,1),(2,3),(2,4)]:
                diff=z[:,:,i,j,p]-z[:,:,i,j,q]
                print(p,q,tab(diff.mean(0),6),trip(diff))
        d=z[:,:,i,:,2]-z[:,:,i,:,1]
        print("difference in increments",trip(d[:,:,0]-d[:,:,1]))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--work",type=Path)
    p.add_argument("--workers",type=int,default=4)
    p.add_argument("--out",type=Path,default=OUT)
    a=p.parse_args()
    if a.work:
        submit(compute,a.work,a.workers,[(g,b) for g in NAMES for b in BLOCKS],location)
        collect(a.work,a.out)
    report(a.out)
