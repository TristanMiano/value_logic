"""Arithmetic and identification checks. Run python checks.py OUT.

No stochastic claims. Each price comparison is made in integer joint-pay
units. Responses with untied classes are compared by exact partition.
"""
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from math import lcm
import sys
import numpy as np
from one import OFFERS, estimate
from regatta import dump


def classes(a):
    m = np.ascontiguousarray(a)
    assert m.ndim==2
    v = m.view(np.dtype((np.void, m.dtype.itemsize*m.shape[1]))).ravel()
    _,idx = np.unique(v,return_inverse=True)
    return idx


def nclass(v):
    return int(v.max())+1


def same_classes(x,y):
    joint = classes(np.column_stack([x,y]))
    assert nclass(x)==nclass(y)==nclass(joint)


def invariant(U):
    """Payoff-table classification with no reference to lessons."""
    count,n,m=U.shape
    d = U[:,:,None,:]-U[:,None,:,:]
    edge = (d.min(-1)<0) & (d.max(-1)>0)
    reach = edge | np.eye(n,dtype=bool)[None,:,:]
    for t in range(n):
        reach = reach | (reach[:,:,t,None]&reach[:,None,t,:])
    for i,j in combinations(range(n),2):
        # Check statewise order across components.
        assert np.all(reach[:,i,j] |
                      ((U[:,i]>=U[:,j]).all(-1)|(U[:,i]<=U[:,j]).all(-1)))
    family = edge.any(-1)
    labels = []
    pairlabels=[]
    for i,j in combinations(range(n),2):
        # Unsigned edge contrast in canonical orientation
        x=d[:,i,j].copy()
        sign = np.sign(x[np.arange(count),(x!=0).argmax(axis=1)])
        pairlabels.append(x*sign[:,None]*edge[:,i,j,None])
        # Relative order when at least one component has an edge
        labels.append((np.sign(x.sum(-1))*(~reach[:,i,j])*
                       (family[:,i]|family[:,j]))[:,None])
        # Is this pair on a line containing its entire component?
        plane=np.zeros(count,dtype=bool)
        for k in range(n):
            y=d[:,i,k]
            cross=np.zeros(count,dtype=bool)
            for u,v in combinations(range(m),2):
                cross |= x[:,u]*y[:,v] != x[:,v]*y[:,u]
            plane |= reach[:,i,k]&cross
        labels.append(x*edge[:,i,j,None]*plane[:,None])
    return classes(np.column_stack(pairlabels)),classes(np.column_stack(pairlabels+labels))


def price_family(m,b):
    """Tests for orientation and components, in common integer units / (unit*m)."""
    unit = lcm(*[2*r*b for r in range(1,b+1)])
    e = np.eye(m,dtype=int)*unit
    for i,j in product(range(m),repeat=2):
        if i==j: continue
        yield e[i]//b,e[j]
        if i>j: continue
        for k in range(m):
            if k in (i,j): continue
            yield (e[k]+e[i]//b)//2, (e[k]+e[j]//b)//2
        for a,c in product(range(1,b+1),repeat=2):
            w=e[i]*a+e[j]*c
            r=max(a,c)
            h=e[j if a>=c else i]//b
            yield (w+h)//(2*r),(w-h)//(2*r)


def private_family(m,b):
    """Tie probes around every candidate crossing. Units / (8*b*b*m)."""
    e=np.eye(m,dtype=int)
    den=4*b*b
    for i,j in combinations(range(m),2):
        for a,c in product(range(1,b+1),repeat=2):
            w=e[i]*a+e[j]*c
            # Avoid integer roundoff in t using a known scaling factor.
            h=(e[j]-e[i])*(a+c)
            yield w*den+h, w*den-h, a+c


def increment(U,x,y,menus):
    px=U@x
    py=U@y
    return np.column_stack([px[:,g].max(-1)+py[:,g].max(-1)-(px+py)[:,g].max(-1)
                            for g in menus])


def check_table(n,m,b):
    tables = np.arange((b+1)**(n*m),dtype=int)
    U=((tables[:,None]//(b+1)**np.arange(n*m))%(b+1)).reshape(-1,n,m)
    pair,allmenus=invariant(U)
    pairs = list(combinations(range(n),2))
    triples=list(combinations(range(n),3))
    D=np.column_stack([increment(U,x,y,pairs+triples) for x,y in price_family(m,b)])
    price=classes(D)
    same_classes(price,allmenus)
    Ds=[]
    for x,y,scale in private_family(m,b):
        d=increment(U,x,y,pairs)
        assert (d%scale==0).all()
        Ds.append((d-d.min(1,keepdims=True))//scale)
    private=classes(np.column_stack(Ds))
    if n>=4:
        same_classes(pair,private)
    return [n,m,b,len(tables),nclass(price),nclass(pair),nclass(private)]


def costs(scores,n):
    return np.stack([scores[:,g].max(1).sum(1)-scores[:,g].sum(2).max(1)
                     for g in OFFERS[n][0]],axis=-1)


def check_binary(n):
    # Unordered tuples suffice since the test tries every order up to reversal.
    points=np.array(list(product(range(6),repeat=2)))
    unique=0
    all_positive=0
    block=[]
    for row in combinations_with_replacement(range(len(points)),n):
        block.append(row)
        if len(block)<1024:
            continue
        prices=costs(points[np.array(block)],n)
        assert (estimate(prices-4,n)==-4).all()
        all_positive+=int((prices.min(axis=1)>0).sum())
        unique+=len(block)
        block=[]
    if block:
        prices=costs(points[np.array(block)],n)
        assert (estimate(prices+1,n)==1).all()
        all_positive+=int((prices.min(axis=1)>0).sum())
        unique+=len(block)
    return [n,unique,all_positive]


def examples():
    q = np.array([[[0,0],[2,-3],[6,-4],[8,-7]],
                  [[0,0],[3,-3],[5,-5],[8,-8]]])
    prices=costs(q,4)
    observed=prices+np.array([[1],[0]])
    assert np.array_equal(observed[0,:6],observed[1,:6])
    assert np.array_equal(observed[:,6],np.array([5,5]))
    assert np.array_equal(observed[:,8],np.array([7,8]))
    assert np.array_equal(estimate(observed,4),np.array([1,0]))
    # Multi-answer ambiguity, price is one in units normalized by n
    for n in (4,5):
        sunk=(1-np.eye(n,dtype=int))[None,:,:]
        p=costs(sunk,n)
        assert np.all(p==1) and np.all(estimate(p,n)==1)
    # Sharpness order for the grid detector at B>=2, scaled p=(3,1)/4
    for b in range(2,33):
        U=np.array([[[0,0],[b,1-b],[1,-1]]])
        pool=np.array([b-1,b])
        other=np.array([3*b,b])-pool
        gap=increment(U,pool,other,[(0,1,2)])-increment(-U,pool,other,[(0,1,2)])
        assert abs(gap[0,0])==1


def run(dest):
    dest.mkdir(parents=True,exist_ok=True)
    examples()
    items=[(3,3,2),(4,2,3),(4,3,1),(4,4,1)]
    rows=[check_table(*x) for x in items]
    print(*rows,sep='\n',flush=True)
    dump(dest/'grid.csv','moves states range tables price_classes unsigned_classes shifted_classes',rows)
    rows=[check_binary(n) for n in (4,5)]
    print(*rows,sep='\n')
    dump(dest/'binary.csv','moves menus all_positive',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
