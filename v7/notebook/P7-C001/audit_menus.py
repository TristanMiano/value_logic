"""Check the drop test against loops and random public circles integrated exactly."""
import sys
import itertools as it
from pathlib import Path
import numpy as np
from menus import subsets, targets, Panel, read
from offer import purchase,allocate


def check(u,x):
    k=len(u)
    pay=u-u.mean()
    a=np.flatnonzero(x==x.max())
    b=np.flatnonzero(x==x.min())
    neighbor=[]
    drop=[]
    for cycle in it.permutations(range(k)):
        succ=dict(zip(cycle,cycle[1:]+cycle[:1]))
        neighbor.extend([[pay[i],pay[succ[i]]] for i in a])
        gap=[round(x[i]-x[succ[i]],10) for i in cycle]
        best=[i for i,g in zip(cycle,gap) if g==max(gap)]
        drop.append(np.mean([[pay[i],pay[succ[i]]] for i in best],axis=0))
    return np.array([np.mean(neighbor,axis=0),np.mean(drop,axis=0),
                     [pay[a].mean(),pay[b].mean()]])


def audit(src):
    rng=np.random.default_rng(78)
    for k in (2,3,4):
        for _ in range(100):
            u=rng.normal(size=k)
            x=rng.integers(-2,3,size=k).astype(float)
            v=targets(x[None,:,None],(u-u.mean())[None,:,None])
            np.testing.assert_allclose(v[:,0],check(u,x),atol=1e-12)
    for name in ("lines","count"):
        p=Panel(name,101)
        d=read(src,name,"control",first=101,n=1)
        for k in (2,3,4):
            rr,w=subsets(p.g,p.test,k)
            np.testing.assert_allclose(w.sum(),1.)
            assert len(rr)==len(set(map(tuple,rr)))
            expect=targets(p.q[rr,:1],((p.pay[rr,0]-p.pay[rr,0].mean(1,keepdims=True))*w[:,None])[...,None])
            np.testing.assert_allclose(d[f"t{k}_ends"][0,:,0],expect[:,0])
            e,t=purchase(d,(name,101,32,True),k)
            j=np.arange(15,39)
            z=allocate(e,t,j)
            for h in range(2):
                es=e[0,h]
                winner=max(j,key=lambda i:min(s[i]-max(s[:3]) for s in es))
                assert winner==z["winner"][0,h]
                for side in (0,1):
                    u=t[0,h,side]
                    if z["ok"][0,h]:
                        assert es[side,winner]>.02+max(es[side,:3])
                        b=es[side,:3].argmax()
                        np.testing.assert_allclose(u[winner]-.02-u[b],z["deploy"][0,h,side])
    print("300 finite offers and two held-out populations verified")


if __name__=="__main__":
    audit(Path(sys.argv[1]))
