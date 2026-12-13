"""Check coordinated and independent partial reports (T181)."""
from itertools import combinations
from math import comb
import numpy as np
from run import problem
from twosides import slopes


def get(x,lam):
    order=np.argsort(x)
    z=np.r_[0.,np.cumsum(np.diff(x[order])/lam[:len(x)-1])]
    return z[np.argsort(order)]


def game():
    g=problem("count")
    n=g.na
    lam=np.array(slopes(8,7)[::-1],float)
    rng=np.random.default_rng(381)
    A=[np.arange(5),np.arange(4,9)]
    w=rng.random((n,256))
    d=np.ones((n,2))
    d[A[0],0]=d[A[1],1]=0.
    Y=np.column_stack([w+d[:,j,None] for j in range(2)])
    q,_=g.solve(g.cells@Y)
    a,b=np.split(q[g.row[0]],2,axis=1)
    for mag in (0.,.01,.5):
        out=np.empty_like(w)
        for ids,x in zip(A,[a,b]):
            for i,v in enumerate(x[ids].T):
                y=get(v+rng.uniform(0,mag,len(ids)),lam)
                out[ids,i]=y-y[np.where(ids==4)[0][0]]
        e=np.ptp(out-w,axis=0).max()
        assert e<=2*mag+1.e-11
        print("max oscillation",mag,e)
    for y in range(4,25):
        for h in range(4,y+1):
            assert slopes(y,h)[1]==4*slopes(y,h)[0]/2


def sizes():
    rng=np.random.default_rng(411)
    for n in range(3,11):
        l=n//2
        sets=[sum(1<<i for i in s) for s in combinations(range(n),l)]
        assert sum(not bool(a&b) for a in sets for b in sets)==len(sets)*comb(n-l,l)
        prob={0:1}
        for k in range(1,7):
            nxt={}
            for mask,count in prob.items():
                for a in sets:
                    nxt[mask|a]=nxt.get(mask|a,0)+count
            prob=nxt
            success=prob.get((1<<n)-1,0)/len(sets)**k
            mu=n*(1-l/n)**k
            assert 1-mu-1.e-13<=success<=1/(1+mu)+1.e-13
    for n in (64,256,1024):
        p=rng.random((500,n.bit_length()+3,n))
        sets=np.argsort(p,axis=-1)[:,:,:n//2]
        hits=np.zeros_like(p,dtype=bool)
        np.put_along_axis(hits,sets,True,axis=-1)
        print("coverage only",n,[np.mean(hits[:,:n.bit_length()-1+t].any(1).all(1))
                                for t in (-3,0,3)])


if __name__=="__main__":
    sizes()
    game()
