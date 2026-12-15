"""Exact toys for 18–20 and numerical stress tests for the converse."""
from fractions import Fraction as F
from itertools import product
from math import log, pi
import numpy as np


def gain(law,k):
    return sum(w*(max(x-k,0)-max(p-k,0)) for w,p,x in law)


def flag(law,k):
    return sum(w*((x>k)!=(p>k)) for w,p,x in law)


def knots(law):
    assert sum(w for w,p,x in law)==1
    assert all(0<=p<=1 and 0<=x<=1 and w>=0 for w,p,x in law)
    for q in set(p for w,p,x in law):
        assert sum(w*(x-p) for w,p,x in law if p==q)==0
    return {F(0),F(1)} | {u for w,p,x in law for u in (p,x)}


def compare(A,B):
    ts=sorted(knots(A)|knots(B))
    square=area=0
    for a,b in zip(ts,ts[1:]):
        assert flag(A,(a+b)/2)==flag(B,(a+b)/2)
        u,v=[gain(A,k)-gain(B,k) for k in (a,b)]
        area+=(b-a)*(u+v)/2
        square+=(b-a)*(u*u+u*v+v*v)/3
    return area,square


def pooled():
    for n in range(1,13):
        h=F(1,2*n)
        A=[(1-2*h,F(1,2),F(1,2))]+[(h,F(1,2),F(x)) for x in (0,1)]
        B=[(h,(2*j+1)*h,2*(j+x)*h) for j in range(n) for x in (0,1)]
        assert compare(A,B)[0]==h/4-h*h/2
    print("Same flag laws attaining both integrated extremes through ratio 12")
    count=0
    for i,j in product(range(8,25),repeat=2):
        if j<=i:
            continue
        a,b=F(i,32),F(j,32)
        z=(a+b)/2
        base=[(F(1,4),p,2*p-z) for p in (a,b)]
        A=base+[(F(1,8),p,x) for p in (a,b) for x in (a,b)]
        B=base+[(F(1,4),p,z) for p in (a,b)]
        assert compare(A,B)==((b-a)**2/16,(b-a)**3/192)
        count+=1
    print("Identical observations before price, exact squared gaps",count)


def prefix(code,width,depth):
    return code >> (width-depth)


def level_tests(forecast,price,k,R,L):
    """Coefficient and requested prefix at each level for a given pair of prices.

    The term requests are constructed with no access to forecast.
    Return the exact average over hash signs and uniform choice of row.
    The inverse probability multiplier cancels in that average.
    """
    old,ask=prefix(price,R,L),prefix(k,R,L)
    requests=[]
    for j in range(1,L+1):
        u=prefix(k,R,j)^1
        req=int((price<k) == bool(u&1))
        requests.append((j,u,req))
    requests.append((L,ask,int(old<ask)))
    for j in range(L+1,R+1):
        u=prefix(price,R,j)^1
        req=(2*(u&1)-1)*int(price<k and old==ask)
        requests.append((j,u,req))
    return sum(s for j,u,s in requests if prefix(forecast,R,j)==u)


def schedule():
    count=0
    # Represent exact dyadic knots by the code of the cell starting there.
    # K runs over the interior midpoints, k over the interior boundaries.
    # P and X are grid-aligned, so any omitted fine ties are identifiable.
    for R in range(2,6):
        n=2**R
        for L in range(1,R):
            for p,k in product(range(1,n),repeat=2):
                table=[level_tests(p,t,k,R,L) for t in range(n)]
                for a,b in product(range(p),range(p+1,n+1)):
                    # unnormalized mass b-p at a and p-a at b
                    def switches(t):
                        return ((b-p)*int(a<=t<p)+(p-a)*int(p<=t<b))
                    score=sum(code*switches(t) for t,code in enumerate(table))
                    actual=(b-p)*max(a-k,0)+(p-a)*max(b-k,0)-(b-a)*max(p-k,0)
                    # When K is in P's finest cell a missing downward
                    # comparison carries mass p-a.
                    assert abs(score-actual)<=p-a
                    count+=1
    print("Queries with two-point calibrated experiments",count)
    # Walsh parity is an unbiased one-bit prefix collision score.
    for r in range(1,6):
        codes=np.arange(1<<r)
        A=np.array([[(-1)**int(p & q).bit_count() for q in codes] for p in codes])
        assert np.array_equal(A @ A.T,(1<<r)*np.eye(1<<r))
    print("Exact public one-bit hash means through 32 prefixes")


def family():
    for D in range(2,13):
        t=[F(1,4)+F(i,2*D) for i in range(D+1)]
        h=t[1]-t[0]
        A,B=[],[]
        theta=[]
        for i in range(1,D+1):
            p=t[i]
            initial={F(0):1-p-F(1,8),F(1):p-F(1,8),**{u:F(1,4*(D+1)) for u in t}}
            pert=initial.copy()
            z=[((i*7+j*3+i*j)%11)-5 for j in range(1,D+1)]
            vec=[F(u*D-sum(z),400*D*D) for u in z]
            for j,a in enumerate(vec):
                pert[t[j]]+=a
                pert[t[j+1]]-=a
            l=[(w,p,x) for x,w in initial.items()]
            r=[(w,p,x) for x,w in pert.items()]
            knots(l)
            knots(r)
            for j,a in enumerate(vec):
                k=(t[j]+t[j+1])/2
                assert flag(r,k)-flag(l,k)==a*(1 if j<i else -1)
            theta.append(vec)
            A.extend((w/D,p,x) for w,p,x in l)
            B.extend((w/D,p,x) for w,p,x in r)
        for j in range(D):
            k=(t[j]+t[j+1])/2
            rhs=h/D*sum(sum(row[:j])+row[j]/2 for row in theta)
            assert gain(B,k)-gain(A,k)==rhs
    print("All local likelihood signs, feasible masses and target gradients D=2..12")


def nuclear_stress(D):
    i=np.arange(D)
    diff=i[:,None]-i[None,:]
    H=np.where(diff<0,1.,np.where(diff==0,.5,0.))
    S=np.where(diff>=0,1.,-1.)
    r=max(1,round(D/log(D)**2))
    trap=1/np.where(diff!=0,diff,np.inf)
    truncated=1/np.where(abs(diff)>r,-diff,np.inf)
    op=lambda a: np.linalg.norm(a,2)
    assert max(op(trap),op(truncated)) < 2*pi
    for a in [H,np.full_like(H,.5),np.clip(.5-diff/(2*r),0,1),
              np.random.default_rng(D).standard_normal(H.shape)]:
        Fmat=(S[:,:,None]*(H[None,:,:]-a[:,None,:])).reshape(D,-1)
        nuclear=np.linalg.svd(Fmat,compute_uv=False).sum()
        direction=H-a
        direction/=np.maximum(np.linalg.norm(direction,axis=1,keepdims=True),1e-16)
        test=(trap[:,:,None]*direction[:,None,:]).reshape(D,-1)
        assert op(test)<=op(trap)+1e-8
        first=(test*Fmat).sum()
        estimate=(abs(trap).sum(1)*np.linalg.norm(H-a,axis=1)).sum()
        assert estimate-4*D**1.5-1e-9<=first<=op(trap)*nuclear+1e-9
        d=D//2
        a0=a[:d,:d]
        assert np.linalg.svd(a0,compute_uv=False).sum()*np.sqrt(D-d)<=nuclear+1e-8
        t0=truncated[:d,:d]
        assert abs((a0*t0).sum())<=op(t0)*nuclear/np.sqrt(D-d)+1e-8
    print("Two operator-norm tests at D",D)


if __name__=="__main__":
    pooled()
    schedule()
    family()
    for n in [8,16,32,64]:
        nuclear_stress(n)
