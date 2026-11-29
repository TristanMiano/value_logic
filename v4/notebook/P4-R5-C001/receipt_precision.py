"""Price any bounded payout law with finitely many positive tickets or an actual finite-bit code."""

from fractions import Fraction as Q
from math import comb,sqrt
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def value(law,price):
    return sum(p*max(0,x-price) for x,p in law.items())


def quantile(law,level):
    before=Q(0)
    for x,p in sorted(law.items()):
        if 2*level<=x+before:
            return 2*level-before
        if 2*level<=x+before+p:
            return x
        before+=p
    return 2*level-before


def add(law,x,p):
    if p:
        law[x]=law.get(x,0)+p


def band(law,k):
    cuts=sorted({Q(0),Q(1),*(quantile(law,Q(i,k)) for i in range(1,k))})
    upper={x:law[x] for x in cuts if x in law}
    lower=dict(upper)
    for l,r in zip(cuts,cuts[1:]):
        mass=sum(p for x,p in law.items() if l<x<r)
        assert r-l+mass<=Q(2,k)
        if mass:
            mean=sum(x*p for x,p in law.items() if l<x<r)/mass
            add(lower,mean,mass)
            add(upper,l,mass*(r-mean)/(r-l))
            add(upper,r,mass*(mean-l)/(r-l))
    assert sum(lower.values())==sum(upper.values())==1
    assert value(law,0)==value(lower,0)==value(upper,0)
    xs=sorted(set(law)|set(upper)|set(lower)|{Q(0),Q(1)})
    gap=Q(0)
    mid_error=Q(0)
    for c in xs:
        l,v,r=(value(dist,c) for dist in (lower,law,upper))
        assert l<=v<=r
        gap=max(gap,r-l)
        mid_error=max(mid_error,abs((r+l)/2-v))
    assert gap<=Q(1,4*k*k)
    return dict(cells=len(cuts)-1,lower_tickets=len(lower),upper_tickets=len(upper),
                width=str(gap),mid_error=str(mid_error),width_bound=str(Q(1,4*k*k)))


def uniform(n,side):
    if side=="both":
        err=1/(2*sqrt(2)+4*(n-1))**2
        t=np.r_[0,sqrt(2*err)+4*np.arange(n)*sqrt(err),1.]
        z=(1-t)**2/2
        z[1:-1]-=err
    elif side=="lower":
        err=1/(8*n*n)
        t=np.r_[0,(np.arange(n)+.5)/n,1.]
        z=np.maximum(t[1:-1,None]-t[None,:],0).mean(0)
    else:
        err=1/(8*(n-1)**2)
        t=np.arange(n)/(n-1)
        z=(1-t)**2/2
    slopes=np.diff(z)/np.diff(t)
    mass=np.diff(np.r_[-1,slopes,0.])
    assert min(mass)>=-1e-11 and np.count_nonzero(mass>1e-10)==n
    assert abs(mass@t-.5)<1e-11
    critical=np.clip(1+slopes,t[:-1],t[1:])
    xs=np.r_[t,critical]
    delta=np.maximum(t[:,None]-xs,0).T@mass-(1-xs)**2/2
    assert abs(abs(delta).max()-err)<1e-10
    if side=="upper":
        assert min(delta)>-1e-10
    if side=="lower":
        assert max(delta)<1e-10
    return dict(tickets=n,side=side,error=float(err))


def rank_vector(vector,budget):
    """Colexicographic rank of separators of a weak composition, including its slack."""
    total=0
    rank=0
    for i,z in enumerate(vector,1):
        total+=z
        rank+=comb(total+i-1,i)
    limit=comb(len(vector)+budget,len(vector))
    assert total<=budget and rank<limit
    return rank,(limit-1).bit_length()


def unrank(rank,length,budget):
    stop=length+budget
    places=[]
    for i in range(length,0,-1):
        lo,hi=i-1,stop
        while hi-lo>1:
            mid=(lo+hi)//2
            if comb(mid,i)<=rank:
                lo=mid
            else:
                hi=mid
        places.append(lo)
        rank-=comb(lo,i)
        stop=lo
    places=places[::-1]
    assert rank==0
    return [p-before-1 for p,before in zip(places,[-1]+places[:-1])]


def scale(k,j):
    eps=Q(1,4**k)
    step=eps/(16*(2**(abs(j-k)//2)))
    budget=Q(1,4*(2**j))//step
    return step,budget


def encode(law,k):
    eps=Q(1,4**k)
    mean_step=eps/4
    word=[(value(law,0)//mean_step,(int(1/mean_step)).bit_length())]
    for j in range(2*k):
        step,budget=scale(k,j)
        m=2**j
        gaps=[]
        for i in range(m):
            l,cen,r=Q(i,m),Q(2*i+1,2*m),Q(i+1,m)
            gap=(value(law,l)+value(law,r))/2-value(law,cen)
            assert gap>=0
            gaps.append(gap//step)
        rank,bits=rank_vector(gaps,budget)
        assert unrank(rank,m,budget)==gaps
        word.append((rank,bits))
    return "".join(format(rank,f"0{bits}b") if bits else "" for rank,bits in word)


def decode(word,k):
    eps=Q(1,4**k)
    pos=int(4/eps).bit_length()
    mean=int(word[:pos],2)*eps/4
    z=[mean,Q(0)]
    grid=4**k
    rows=[]
    bounds=[]
    def restriction(terms,low,high):
        row=len(bounds)
        rows.extend((row,a,float(v)) for a,v in terms)
        rows.extend((row+1,a,float(-v)) for a,v in terms)
        bounds.extend((float(high),float(-low)))
    restriction([(0,1)],mean,mean+eps/4)
    for j in range(2*k):
        step,budget=scale(k,j)
        n=2**j
        size=(comb(n+budget,n)-1).bit_length()
        vec=unrank(int(word[pos:pos+size],2) if size else 0,n,budget)
        pos+=size
        next_layer=[]
        for i,(l,r) in enumerate(zip(z,z[1:])):
            mid=(l+r)/2-vec[i]*step
            next_layer.extend((l,mid))
            a=i*(grid//n)
            b=(i+1)*(grid//n)
            restriction([(a,Q(1,2)),(b,Q(1,2)),((a+b)//2,-1)],vec[i]*step,(vec[i]+1)*step)
        z=next_layer+[z[-1]]
    assert pos==len(word)
    # A law on this grid exists: randomly round the original payout to its two
    # bounding grid points, preserving its mean and all quotes at grid nodes.
    for i in range(1,grid):
        row=len(bounds)
        rows.extend(((row,i-1,-1.),(row,i,2.),(row,i+1,-1.)))
        bounds.append(0.)
    restriction([(1,1),(0,-1)],-Q(1,grid),0)
    restriction([(grid,1),(grid-1,-1)],-Q(1,grid),0)
    rid,col,dat=zip(*rows)
    matrix=coo_matrix((dat,(rid,col)),shape=(len(bounds),grid+1)).tocsr()
    lp=linprog(np.zeros(grid+1),A_ub=matrix,b_ub=bounds,bounds=[(0,1)]*grid+[(0,0)],method="highs")
    assert lp.success
    masses=np.diff(np.r_[-1.,grid*np.diff(lp.x),0.])
    assert min(masses)>-1e-8 and abs(sum(masses)-1)<1e-8
    return np.array(z,dtype=float),lp.x


def check_code(law,k):
    word=encode(law,k)
    direct,prices=decode(word,k)
    xs=sorted(set(law)|{Q(i,4**k) for i in range(4**k+1)})
    truth=np.array([float(value(law,x)) for x in xs])
    grid=np.linspace(0,1,4**k+1)
    checks=[np.max(abs(np.interp(np.array(xs,float),grid,z)-truth)) for z in (direct,prices)]
    assert max(checks)<=4.**-k+1e-8
    return dict(k=k,tolerance=4.**-k,bits=len(word),direct_max=float(checks[0]),coherent_max=float(checks[1]))


def main():
    rng=np.random.default_rng(141731)
    points=sorted(rng.choice(np.arange(301),31,replace=False))
    counts=rng.integers(1,25,len(points)).tolist()
    families={"scattered":{Q(int(x),300):Q(y,sum(counts)) for x,y in zip(points,counts)},
              "atoms":{Q(0):Q(1,4),Q(1,7):Q(1,3),Q(1,2):Q(1,6),Q(5,7):Q(1,8),Q(1):Q(1,8)},
              "dyadic":{Q(i,64):Q(1,64) for i in range(64)}}
    ans=dict(bands={name:[band(law,k) for k in (2,4,8,16)] for name,law in families.items()},
             uniform=[uniform(n,s) for n in (2,4,8,16,32) for s in ("lower","both","upper")],
             codes={name:[check_code(law,k) for k in (2,3,4)] for name,law in families.items()})
    Path("receipt_precision.json").write_text(json.dumps(ans,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
