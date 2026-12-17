"""Structural, payoff and mutation tests for the clipped courts."""
import numpy as np
from courts import *
from blood import dynasty,unit


def compare(h):
    base,dirs,labels=court(h)
    masks,q=orbits(N)
    legal_spots=labels>=0
    assert q==F
    assert np.array_equal(np.bincount(labels[legal_spots]),LENS*(np.arange(F)>=h))
    for j in np.where(legal_spots)[0]:
        assert masks[j//10-1,j%10-1]==labels[j]
        immune=not any(labels[j+d]>=0 and labels[j-d]>=0 for d in dirs)
        assert immune==(labels[j]==h)
    rng=np.random.default_rng([9401,h])
    moves=np.empty(N*N,np.int32)
    for _ in range(40):
        w=unit(rng.normal(size=F))
        p=1
        passes=0
        b=base.copy()
        l=np.zeros(F,np.int16)
        r=np.zeros_like(l)
        while passes<2:
            count=candidates(b,p,dirs,moves)
            if count==0:
                passes+=1
            else:
                tally(b,labels,l)
                for j in moves[:count]:
                    c=b.copy()
                    place(c,j,p,dirs)
                    assert np.all(c[~legal_spots]==2)
                    assert not np.any((labels==h)&(b==-p)&(c==p))
                    tally(c,labels,r)
                    assert abs(p*w@(r-l)-delta(b,dirs,p,j,w,labels))<1.e-8
                    v=c.reshape(10,10)[2:8,2:8]
                    assert abs(value(r,0)-v.mean())<1.e-10
                    assert abs(value(r,2)-v[1:-1,1:-1].mean())<1.e-10
                place(b,int(rng.choice(moves[:count])),p,dirs)
                passes=0
            p=-p
    for side in (1,-1):
        a=unit(rng.normal(size=F))
        b=unit(rng.normal(size=F))
        for j in range(100):
            s=simulate(h,j,side,a,b,.1,.2,-1.,1.)
            z=simulate(h,j,-side,b,-a,.2,.1)
            assert np.array_equal(s,-z)
    for t in range(5):
        first=0 if t<2 else 2
        raw,uses,tree,earn=dynasty(h,70127,first,t,0,4)
        assert np.allclose((raw**2).sum(2),1.)
        assert np.allclose(earn.sum(1),0.)
        assert np.isin(uses,[-1.,1.]).all()
        if t==1:
            alt=dynasty(h,70127,1,t,1,4)
            assert np.array_equal(alt[0],raw)
        assert np.all(tree>=-1) and np.all(tree<len(raw[0]))
    print(h,'immune class and action parity, orientation, interior returns and ancestry passed',flush=True)


if __name__=='__main__':
    for h in (0,1,2):
        compare(h)
