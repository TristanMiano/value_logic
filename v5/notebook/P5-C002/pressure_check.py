"""Integer bounds for all near-optimal records. Codex (GPT-6), P5-C002.

Use ordinary Python with assertions enabled. No floating-point bounds.
"""
import hashlib
from math import comb, ceil, floor
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from finite_records import dual

K, N, A = 60, 3200, 10**13
assert A%N==0
TAU, NEW = F(95,100),F(98,100)
assert __debug__


@lru_cache(None)
def powers(m,price,side):
    """Scale by A and round down (side=0) or up (side=1)."""
    def ratio(x,y):
        return (x+side*(y-1))//y
    # exp(2h) at node i is 2^(i/d), d an integer here.
    d = price*m*N/(4*K)
    assert d.denominator==1
    d = int(d)
    unit = 10**22
    lo,hi = unit,2*unit
    target = 2*unit**d
    while hi-lo>1:
        mid = (lo+hi)//2
        if mid**d<=target:
            lo=mid
        else:
            hi=mid
    assert lo**d<=target<hi**d
    y=unit
    matrix,bonus=[],[]
    for i in range(N+1):
        x=ratio((y-unit)*A,y+unit)
        assert 0<=x<=A
        row=[A]
        for _ in range(m+1):
            row.append(ratio(row[-1]*x,A))
        matrix.append(row)
        bonus.append(ratio((A+x)**m,2**K*A**(m-1)))
        y=ratio(y*(lo+side),unit)
    return np.array(matrix,np.int64),np.array(bonus,np.int64)


def moments(c,h,price,pin,side):
    # D and E have nonnegative coefficients totaling 2^(m-K).
    m=len(h)
    mat,bonus=powers(m,price,side)
    d=mat[:,:m+1]@c
    e=mat[:,1:]@(c-h).T+mat[:,:m]@h[:,1:].T
    if pin:
        d=d+bonus
        e=e+bonus[:,None]
    return d,e


def bound(c,h,price,pin,upper):
    m=len(h)
    # All dot products, prefix sums and endpoint adjustments fit in int64.
    assert m in [66,75] and c.sum()==2**(m-K)
    assert np.all(0<=h) and np.all(h<=c) and not h[:,0].any()
    assert max(2*2**(m-K)*A,2*(N+1)*A*m)<2**63
    side=int(upper)
    d,_=moments(c,h,price,pin,1-side)
    _,e=moments(c,h,price,pin,side)
    # This product and division use Python integers.
    d=d.astype(object)[:,None]
    field=(e.astype(object)*A+side*(d-1))//d
    field=np.minimum(field,A).astype(np.int64)
    assert field.min()>=0 and field.max()<=A
    # Twice the trapezoid integral up to each node minus the square.
    area=2*np.cumsum(field,axis=0)-field[0]-field
    area-=np.arange(N+1,dtype=np.int64)[:,None]**2*(A//N)
    if upper:
        origin=F(1,2**K) if pin else F(0)
        return origin+F(int(area.max(0).sum()),N*A*m)+F(4*K+1,4*N*N)
    return F(int(area.sum(1).max()),N*A*m)-F(K,N*N)


def verify(m,b,hasher):
    checks=np.random.default_rng([58177,K,m,b]).integers(0,2**K,size=m,dtype=np.uint64)
    for x in checks:
        hasher.update(int(x).to_bytes(8,'little'))
    assert len(set(map(int,checks)))==m and checks.min()>0
    rank,c,h=dual(checks)
    assert rank==K
    c,h=c.astype(np.int64),h.astype(np.int64)
    lo=bound(c,h,TAU,False,False)
    if m==66:
        hi=bound(c,h,TAU,True,True)
        return (hi-lo)*K/TAU
    # Fourier inversion on the code, counts at distances 1, 2 and 3.
    for j in range(1,4):
        count=sum(int(v)*(-1)**t*comb(i,t)*comb(m-i,j-t)
                  for i,v in enumerate(c) for t in range(j+1))
        assert count==0 if j<3 else count>=2**(m-K)
    hi=bound(c,h,NEW,False,True)
    gross=(NEW*lo-TAU*hi)/(NEW-TAU)
    return 1-(1-gross)*F(m,6)


def main():
    hasher=hashlib.sha256()
    for m in [66,75]:
        numbers=[verify(m,b,hasher) for b in range(8)]
        print(m,"upper on MAP" if m==66 else "lower on collision")
        print("outward, millionths",*[ceil(z*10**6) if m==66
                                           else floor(z*10**6) for z in numbers])
        slope=K/TAU if m==66 else F(m,6)*NEW/(NEW-TAU)
        worst=max(numbers) if m==66 else min(numbers)
        assert worst<F(48,1000) if m==66 else worst>F(777,1000)
        print("exact intercept",worst,"slope magnitude",slope)
        print("loss .0005",worst+(-1 if m==75 else 1)*slope/2000)
    print("coefficient sha256",hasher.hexdigest())
    assert hasher.hexdigest()=="196008e472136f754ba1fb189f61269206cc200f2b31d63e41667fa635ee572a"


if __name__=="__main__":
    main()
