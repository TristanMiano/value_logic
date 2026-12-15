"""Exact four-leaf trees and numeric slot corrections, without training."""
from itertools import product,combinations,permutations
import numpy as np
from fractions import Fraction as F

cube=list(product([0,1],repeat=4))
full=(1<<len(cube))-1
input_bits=[sum(row[i]<<t for t,row in enumerate(cube)) for i in range(4)]
columns=np.arange(1<<16,dtype=np.int64)[:,None]
tables=((columns>>np.arange(16))&1).reshape(-1,2,2,2,2)


def combine(a,b):
    parts=[a&b,a&(full^b),(full^a)&b,(full^a)&(full^b)]
    values={0}
    for v in parts:
        values.update({s|v for s in values})
    return values


def collapse(order):
    states={input_bits[order[0]]}
    for k in order[1:]:
        states=set().union(*(combine(s,input_bits[k]) for s in states))
    return states


def cut(sub):
    rest=[j for j in range(4) if j not in sub]
    s=tables.transpose([0]+[a+1 for a in list(sub)+rest])
    f=s.reshape(len(s),2**len(sub),-1)
    labels=np.sort(f@(1<<np.arange(f.shape[-1])),axis=-1)
    return np.sum(np.diff(labels)>0,axis=1)<2


def logic():
    cuts={pair:cut(pair) for n in [2,3] for pair in combinations(range(4),n)}
    valid=set()
    for order in permutations(range(4)):
        tree=collapse(order)
        ok=cuts[tuple(sorted(order[:2]))]&cuts[tuple(sorted(order[:3]))]
        assert set(np.where(ok)[0])==tree
        valid|=tree
    h=set().union(*(combine(x,y) for x in combine(*input_bits[:2]) for y in combine(*input_bits[2:])))
    assert h==set(np.where(cuts[(0,1)]&cuts[(2,3)])[0])
    # All binary trees with four leaves, including the three balanced splits.
    all_trees=set(valid)
    for j in range(1,4):
        x=cuts[(0,j)]
        y=cuts[tuple(k for k in range(1,4) if k!=j)]
        all_trees.update(np.where(x&y)[0])
    counts={3:0,4:0}
    for rule in all_trees-valid:
        A=tables[rule]
        values=min(len(np.unique(np.moveaxis(A,j,-1).reshape(-1,2),axis=0)) for j in range(4))
        counts[values]+=1
    print('all trees',len(all_trees),'additional by last residuals',counts)
    f=(input_bits[0]&input_bits[1])|(input_bits[2]&input_bits[3])
    assert f not in valid and f in h
    gaps=[]
    for a,b,c,d in cube:
        z=c*d+(1-c*d)*F(b,2)
        w=(2*z+a)/3
        y=a*b or c*d
        assert (w>F(1,2))==bool(y)
        gaps.append(abs(w-y))
    assert max(gaps)==F(1,3)
    print('any chain',len(valid),'fixed balanced',len(h),'extra',len(h-valid),
          'worst cash',max(gaps)**2/2)


def stochastic(rng):
    for trial in range(2000):
        u=rng.integers(2,size=(3,2,2))
        # Nonnegative mixture of Boolean and arbitrary stochastic gates.
        eps=rng.uniform(0,1)
        v=eps*rng.uniform(0,1,(3,2,2))+(1-eps)*u
        def real(a,b,c,d):
            return np.array([1-v[0,a,b],v[0,a,b]])@v[2]@np.array([1-v[1,c,d],v[1,c,d]])
        p=np.array([real(*x) for x in cube])
        f=p>.5
        err=max(abs(f-p))
        if err<1/3:
            delta=err/(1-err)
            for j,h in enumerate([f.reshape(4,4),f.reshape(4,4).T]):
                _,lab=np.unique(h,axis=0,return_inverse=True)
                assert max(lab)<=1
                if max(lab)==1:
                    a=v[j].ravel()
                    assert min(max(abs(a-lab)),max(abs(1-a-lab)))<=delta+1.e-10


def roles(rng):
    # Compare the flagged reader rule with direct evaluation for every
    # pattern of two reading conventions and independently chosen leaf rates.
    count=0
    for i,j in product([0,1],repeat=2):
        for depth in (1,2,3,4):
            n=256
            a=rng.random((n,2**depth,2))
            b=a.copy()
            for k in range(2**depth):
                q=i
                for pos in range(1,depth):
                    q^=j if (k>>pos)&1 else i
                if q:
                    b[:,k]=b[:,k,::-1]
            for level in range(depth):
                u=rng.random((n,a.shape[1]//2,2,2))
                def combine_here(x,y):
                    return np.einsum('bnhk,bnkl,bnhl->bnh',
                        np.stack([1-x,x],-1),u,np.stack([1-y,y],-1))
                l,r=b[:,::2],b[:,1::2]
                a=combine_here(a[:,::2],a[:,1::2])
                b=combine_here(l[:,:,::-1] if i and level else l,
                               r[:,:,::-1] if j and level else r)
            y=b[:,:,::-1] if i else b
            assert np.allclose(a,y,atol=1.e-13,rtol=0.)
            count+=n
    print('trees after correction',count)


if __name__=='__main__':
    logic()
    rng=np.random.default_rng(9083)
    stochastic(rng)
    roles(rng)
