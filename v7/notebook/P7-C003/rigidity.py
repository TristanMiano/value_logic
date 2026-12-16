"""Exact fixed-price vectors under global narrow review.
P7-C003 · Codex (GPT-6). SymPy rational arithmetic for proofs, no cosine calls.
"""
from itertools import combinations
import sys
from pathlib import Path
from math import gcd,lcm
from functools import lru_cache
from sympy import Matrix,Rational as Q,diag
from measure import table

# Coordinates on a centered triple. Counterclockwise list in first two entries.
RAYS=[(2,-1,-1),(1,0,-1),(1,1,-2),(0,1,-1),(-1,2,-1),(-1,1,0),
      (-2,1,1),(-1,0,1),(-1,-1,2),(0,-1,1),(1,-2,1),(1,-1,0)]
T=(4,4,4,3,3,3,6,3,6)  # common denominator last
W=(4,4,4,3,3,3,3,6,6)
ZERO=(0,)*8+(1,)


def price(v):
    return ([abs(x) for x in v]+[Q(abs(v[(j+1)%3]-v[(j+2)%3]),2) for j in range(3)]
            +[max(v),-min(v)])


@lru_cache(None)
def spanning():
    masks=set()
    for c in combinations(range(12),3):
        all_rays=sorted(set(c)|{(j+1)%12 for j in c})
        for n in range(2,len(all_rays)+1):
            masks.update(combinations(all_rays,n))
    faces=[]
    for m in sorted(masks):
        if len(m)>2 and max(j-i for i,j in zip(m,m[1:]+(m[0]+12,)))>=6:
            continue
        vectors=[RAYS[i] for i in m]
        z=Matrix(vectors).T.nullspace()
        if not z:
            continue
        basis=Matrix.hstack(*z)
        x=Matrix([price(v) for v in vectors]).T*basis
        if x.rank()==x.cols:
            faces.append((basis,x))
    assert len(masks)==1124 and len(faces)==476
    return faces


def integer(m):
    den=lcm(*(int(v.q) for v in m))
    return [tuple(int(v*den) for v in row) for row in m.tolist()],den


def system(cost):
    weight=diag(*cost)
    result=[]
    for basis,x in spanning():
        inv=(x.T*weight*x).inv()*x.T*weight
        cert,_=integer(basis*inv)
        price_map,den=integer(x*inv)
        result.append((cert,price_map,den))
    return result


def dot(v,u):
    return sum(a*b for a,b in zip(v,u))


def reduce_point(y,q):
    b=gcd(*y,q)
    return tuple(v//b for v in y)+(q//b,)


def image(rule,t):
    cert,mat,q=rule
    if any(dot(row,t)<0 for row in cert):
        return None
    return reduce_point([dot(row,t) for row in mat],q*t[-1])


def mix(a,b,parts=4):
    return reduce_point([parts*x*b[-1]+a[-1]*y for x,y in zip(a[:8],b[:8])],
                        (parts+1)*a[-1]*b[-1])


def numerator(a,t,cost):
    return sum(w*(x*t[-1]-y*a[-1])**2 for x,y,w in zip(a,t,cost))


def verdict(a,law,cost):
    t=mix(a,T)
    v=numerator(a,t,cost)
    # Check all alternatives unless a strict improvement is found.
    tie=False
    for rule in law+[None]:
        b=image(rule,t) if rule else ZERO
        if b is None or b==a:
            continue
        gap=numerator(b,t,cost)*a[-1]**2-v*b[-1]**2
        if gap<0:
            return 0
        tie|=(gap==0)
    return 1 if tie else 2


def run(work,settings):
    rows=[]
    for f in settings:
        cost=[f]*6+[3*(1000-f)]*2
        law=system(cost)
        cand={image(rule,T) for rule in law}
        cand.discard(None)
        cand.add(ZERO)
        best=[(a,k) for a in sorted(cand) if (k:=verdict(a,law,cost))]
        assert (T,2) in best
        for a,k in best:
            rows.append(dict(binary=f,candidates=len(cand),number=len(best),
                unique=k==2,founder=a==T,
                **{'r'+str(i+1):x for i,x in enumerate(a[:-1])},den=a[-1]))
        print(f,len(cand),len(best),flush=True)
    table(work,'rigidity',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),list(map(int,sys.argv[2:])) or [900,928,929,950])
