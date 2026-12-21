"""Finite checks supporting the arguments in laws.md. No simulations."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import sys

import numpy as np

sys.path.append(str(Path(__file__).resolve().parents[2] / "P7-C005"))
from book import table

TYPES=np.array(list(product([1,9],repeat=2)))
X,Y=TYPES.T
# Elect to work on 0..4. Dot product divided by 20 gives an expected grade.
PROBS=np.column_stack([10-X,X,10-Y,Y])
BLOCKS=np.array(list(product(range(5),repeat=4)))
VALUES=BLOCKS@PROBS.T
BASIC=[[0,2,1,3],[1,3,0,2]]+[[0,3,c,d] for c,d in product((0,1),(2,3))]


def exact_system():
    # Any successful grading at either extreme of the bonus lottery
    # recovers a binary sign in EACH league for every class.
    active=np.minimum(VALUES//20,3)
    solvable=np.all(np.diff(np.sort(active),axis=1)>0,axis=1)
    pairs={tuple(t):row for t,row in zip(active[solvable],BLOCKS[solvable])}
    assert solvable.sum()==len(pairs)==8
    return pairs


def stats(ix,signals):
    use=np.array(signals)
    # ix decodes the class from the signal.
    cov=0
    g=F(1,2)
    wp=[]
    for j in range(2):
        # Signals from the four deterministic exhibition outcomes
        lo=1+2*j
        m=np.bincount(use[lo:lo+4],minlength=4)
        assert m.max()<=2
        n=F(0)
        detach=F(0)
        hold=F(0)
        curr=[]
        for i,k in permutations(range(4),2):
            if ix[i,j]==ix[k,j]:
                continue
            e=F(int(m[i]*m[k]),12)
            if not e:
                continue
            r=F(1,16)
            d=F(int(ix[i,j]-ix[k,j]),40)
            z=g*r+(1-g)*e
            b=g*r*d/z
            assert abs(b)>=F(3,95)
            curr.append(abs(b))
            # Correcting bids to zero loses z*b^2. Learning the context
            # as well saves the other part of the decomposition.
            hold+=z*b**2
            detach+=g*r*(d-b)**2+(1-g)*e*b**2
            if b>0:
                n+=e
        assert n in (F(3,12),F(4,12))
        cov+=n*12
        wp.append((min(curr),hold,detach))
    return int(cov),wp


def all_codes(out):
    known=exact_system()
    facts=[]
    visited=set()
    for swap,fx,fy in product((0,1),repeat=3):
        # Input positions become the canonical positions under a signed
        # permutation of aptitude axes. Apply the same relabeling to
        # the four classes when inverting a code.
        pos=np.arange(4)
        if swap:
            pos=pos[[2,3,0,1]]
        if fx:
            pos=pos[[1,0,2,3]]
        if fy:
            pos=pos[[0,1,3,2]]
        inverse=np.argsort(pos)
        ix=TYPES.copy()
        if fx:
            ix[:,0]=10-ix[:,0]
        if fy:
            ix[:,1]=10-ix[:,1]
        if swap:
            ix=ix[:,::-1]
        decoder=tuple(np.argsort([2*(a>1)+(b>1) for a,b in ix.tolist()]))
        visited.add(decoder)
        t=known[decoder]
        assert np.array_equal(ix[np.array(decoder)],TYPES)
        assert tuple(np.minimum(t,3)[pos]) in map(tuple,BASIC)
        for a,b in product(BASIC,repeat=2):
            marks=np.r_[np.array(a)[inverse],np.array(b)[inverse]]
            count,wp=stats(ix,marks)
            assert count in (7,8)
            fixed=np.array_equal(marks,np.tile(np.minimum(t,3),2))
            facts.append(dict(orientation=''.join(map(str,decoder)),symbols=''.join(map(str,marks)),
                              integral=int(fixed),paid=count,min_bid=min(w[0] for w in wp),
                              min_hold=min(w[1] for w in wp),max_hold=max(w[1] for w in wp),
                              separate=(wp[0][2]+wp[1][2])/2))
            if fixed:
                assert count==7 and min(w[0] for w in wp)==F(3,55)
    assert visited==set(known) and sum(r['integral'] for r in facts)==8
    summary=[]
    for tags,rows in [('integral',[row for row in facts if row['integral']]),('outer',facts)]:
        summary.append(dict(case=tags,count=len(rows),min_paid=min(r['paid'] for r in rows),
                            max_paid=max(r['paid'] for r in rows),min_bid=min(r['min_bid'] for r in rows),
                            hold_low=min(r['min_hold'] for r in rows),hold_high=max(r['max_hold'] for r in rows),
                            separate_low=min(r['separate'] for r in rows),
                            separate_high=max(r['separate'] for r in rows)))
    table(out,'classes',summary)
    return known


def extra(out):
    rows=[]
    # Include both endpoints h=0 and h=1. Because the score changes
    # continuously before rounding, each class visits an integer interval.
    for b in range(2,17):
        code=np.minimum((VALUES*b)//80,b-1)
        lo=np.minimum(code[:,None,:],code[None,:,:])
        hi=np.maximum(code[:,None,:],code[None,:,:])
        disjoint=np.ones(lo.shape[:2],bool)
        for j,k in permutations(range(4),2):
            disjoint &= (hi[:,:,j]<lo[:,:,k])|(hi[:,:,k]<lo[:,:,j])
        idx=np.where(disjoint)
        s=np.c_[BLOCKS[idx[0]],BLOCKS[idx[1]]]
        marks=np.minimum(s*b//4,b-1)
        possible=np.ones(len(s),bool)
        lower=lo[idx]
        upper=hi[idx]
        for j in (0,1):
            tag=marks[:,1+2*j:5+2*j,None]
            overlap=((lower[:,None,:]<=tag)&(tag<=upper[:,None,:])).any(1)
            both=overlap[:,TYPES[:,j]==1].any(1)&overlap[:,TYPES[:,j]==9].any(1)
            possible &= ~both
        best=''.join(map(str,s[near])) if (near:=np.argmax(possible) if possible.any() else None) is not None else '-'
        rows.append(dict(bins=b,full=len(s),safe=int(possible.sum()),example=best))
    table(out,'precision',rows)


if __name__=='__main__':
    out=Path(sys.argv[1])
    all_codes(out)
    extra(out)
