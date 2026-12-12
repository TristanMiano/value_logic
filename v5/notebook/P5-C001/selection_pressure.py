"""Fair pricing with shared binary shocks, P5-C001, Codex (GPT-6.3 Astra).
Exact walk masses, then independent converged feedback runs. NumPy 2.2.5.
"""
from math import fsum, comb, exp, pi, sqrt
import numpy as np


def discord(d):
    return 2*exp(-abs(d))/(1+exp(-abs(d)))**2


def fair_walk(t):
    # Equal starting shares and selection intensity one. Integer binomial
    # masses. Terms beyond 50 from the origin total below 4e-22.
    return fsum(discord(2*j-t)*(comb(t,j)/2**t)
                for j in range(max(0,(t-50)//2), min(t,(t+50)//2)+1))


def repeat(k, count, seed):
    rng=np.random.default_rng(seed)
    d=np.zeros(count)
    # Even the omitted stationary tail has size <= exp(-16)*k**2.
    length=int(np.ceil((16-3*np.log(k))/k))
    for _ in range(length):
        d *= 1-k
        d += 2.0*rng.integers(0,2,size=count,dtype=np.int8)-1
    q=k*d
    assert max(abs(q))<1
    a=np.abs(q)
    e=a**3/72
    # Above .5 use a fully revealing law with mean q. Integrate piecewise
    # linear differences from true world 0 on exact cost knots.
    for i in np.flatnonzero(a>.5):
        knots=sorted(set([-1.,-.8,q[i],0.,.8,1.]))
        diff=[.5*(1+q[i])*(1-x)-max(q[i]-x,0)-max(.8-abs(x),0)/8 for x in knots]
        e[i]=sum((r-l)*(u*u+u*v+v*v)/6
                 for l,r,u,v in zip(knots,knots[1:],diff,diff[1:]))
    p=np.exp(-abs(d))
    j=2*p/(1+p)**2
    def se(a):
        return a.std(ddof=1)/sqrt(count)
    v=d*d
    assert abs(v.mean()-1/(k*(2-k)))<6*se(v)
    print(f"k={k:.6f}  disagreement {j.mean():.6f} ({se(j):.6f})",
          f"loss {e.mean():.6g} ({se(e):.3g})",
          f"ratios {j.mean()/sqrt(k):.4f} {e.mean()/k**1.5:.5f}")


if __name__=="__main__":
    for n in (0,16,256,4096):
        print("fair quote n =",n, "disagreement", fair_walk(n))
    print("limiting ratios", 2/sqrt(pi),1/(72*sqrt(pi)))
    for a in (4,6,8):
        repeat(2.**(-a),32768,207345+a)
