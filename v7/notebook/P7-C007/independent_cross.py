"""Recompute physical changes of authority by moving each legal side with
both an adversary's and its own choice operator. Reprice advisers explicitly.
"""
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np
import later
import support
from tree_check import options
from clubs import folder


def rules(root,n,i):
    total=0
    for order in ('a','practice'):
        with np.load(folder(root,n,i)/(order+'.npz')) as f:
            post=f['y'][:7]
            scores=f['v'][:7,:,1:3,1]
        @lru_cache(None)
        def solve(position,p,passed):
            nonlocal total
            t=np.array(position).reshape(n,n)
            choices=list(options(t,p))
            if not choices:
                if passed:
                    total+=1
                    k=int(t.sum())
                    return (k,-k,k,-k)
                return solve(position,-p,True)
            v=[solve(tuple(int(x) for x in z.flat),-p,False) for z in choices]
            normal=max if p==1 else min
            flipped=max if p==-1 else min
            return tuple((normal if j<2 else flipped)(h[j] for h in v) for j in range(4))
        for pair,table in zip(post,scores):
            for move,y in zip(pair,table):
                got=solve(tuple(int(x) for x in move.flat),-1,False)
                assert tuple([y[0],y[1],-y[1],-y[0]])==got
        solve.cache_clear()
    print(n,i,'terminal boards per cache',total,flush=True)


def bill():
    rng=np.random.default_rng(8192)
    for k in range(100):
        x=rng.normal(size=3)
        y=rng.normal(size=3)
        p=rng.uniform(.01,.25,size=3)
        decide=rng.normal(size=3)
        def rev(d,a,b):
            return np.where(d>p,b-p,a)
        q=rev(decide,x,y)
        r=rev(-decide,y,x)
        from appointment import contract
        charge=.5*(contract(decide,y-x,p)+contract(-decide,x-y,p))
        assert abs(.5*(q+r-x-y).mean()-charge)<1.e-12
    print('300 two-menu checks')


if __name__=='__main__':
    root=Path(sys.argv[1])
    for n in (10,22):
        rules(root,n,643)
    bill()
