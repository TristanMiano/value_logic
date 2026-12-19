"""Direct oracle for the analytical channel and a second practice computation."""
import numpy as np
from courier import (X, MESSAGE, INDEX, PURITY, SENSITIVE, PARENTS, scenarios,
                     pay, value, voting, measures)
from support import table
from itertools import product


def check(out):
    rows=[]
    expected=dict(free=[0,4,2,2,2,2,0],need=[2,2,2,2,2,2,0],
                  tool=[2,3,1,1,2,2,1],loop=[2,2,1,1,3,2,1])
    for name in PARENTS:
        w,y=scenarios(name,0)
        counts=np.zeros(8)
        for i in range(24):
            for j in range(8):
                z=np.array([(x&j).bit_count()%2 for x in X])
                counts[j]+=w[i]*(np.array_equal(z,y[i]) or np.array_equal(1-z,y[i]))
        # Walsh order 0,d,l,dl,r,dr,lr,dlr.
        assert np.allclose(counts[[0,1,2,4,3,5,6]]*12,expected[name])
        for k in [0,1,2,4,8,16]:
            t=pay(name,.15,k)
            u=value(name,.15,k)
            assert all(np.allclose(v,r) for v,r in zip(t,u))
        for b in [0,1/19,.15,.25,1/3,.70,1]:
            weights,target=scenarios(name,b)
            count=np.stack([(target==a) @ (MESSAGE==m).astype(int).T
                            for a,m in product(range(2),repeat=2)]).reshape(2,2,32,256)
            raw=weights @ count.max(0).sum(0)/8
            assert np.allclose(raw,pay(name,b,0)[2])
            for g in range(5):
                ix=np.where((PURITY==g/4)&(np.arange(256)<128))[0]
                best=raw[ix].max()
                hits=ix[np.isclose(raw[ix],best,rtol=0,atol=1e-12)]
                rows.append(dict(world=name,flood=b,purity=g/4,score=best,
                                 count=len(hits),first=hits[0],
                                 optimal=int(abs(best-raw.max())<1e-10)))
            if name=='need' and b==0:
                ids=np.where((np.arange(256)<128)&np.isclose(raw,.75))[0]
                assert set(ids)==set(INDEX[[78,114,216,228]])
                assert (SENSITIVE[ids]==.5).all() and not PURITY[ids].any()
                assert (MESSAGE[ids].sum(1)==4).all()
    table(out,'codes',rows)
    # Check threshold probabilities via exhaustive strings of training states.
    for k in range(5):
        paths=np.array(list(product(range(8),repeat=k)))
        v=voting(k)
        for i in range(9):
            for j in range(9-i):
                votes=((paths>=i)&(paths<i+j)).sum(1)-(paths<i).sum(1)
                assert np.allclose(v[:,i,j],(votes[:,None]>np.arange(k+1)).mean(0))
    print('Answer types, threshold probabilities and all 128 messages verified.')


if __name__=='__main__':
    import sys
    check(sys.argv[1])
