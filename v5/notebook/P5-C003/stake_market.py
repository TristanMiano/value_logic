"""Checks of Theorems 171-172. All cost calculations use units of 24."""
from itertools import combinations
from math import sqrt, prod
import numpy as np
from scipy.optimize import brentq

R = .25


def P(a, b):
    return 2 - 3*a - b + a*a + a*b + b*b - a*a*b


def C(c):
    return P(R*c, R*(1-c)) / R


def slope(c):
    return -3*(R*c)**2 - 2*(1-R)*R*c + R + 2


def uniform(M, m):
    """Backward shooting, c0=0 and cm+1=1. Stop at the first unused owner."""
    if M <= slope(1)/3 or not m:
        return np.array([])
    def gaps(j, end):
        y = 1.
        g = end
        points = []
        for _ in range(j):
            y -= g
            points.append(y)
            # Stopping here is enough to tell the sign for bisection.
            if y <= 0.:
                return -g, points
            g = sqrt(g*g + slope(y)/(3*M))
        return y-g, points[::-1]
    for j in range(1,m+1):
        end = brentq(lambda z:gaps(j,z)[0], 0, 1, xtol=1e-15)
        if 3*M*end**2 <= slope(1)+1e-12 or j == m:
            x=np.array(gaps(j,end)[1])
            g=np.diff(np.r_[0, x, 1])
            assert np.all(g>0)
            assert np.max(abs(slope(x)-3*M*(g[:-1]**2-g[1:]**2)))<1e-7
            return x
    raise AssertionError


def symbolic():
    import sympy as q
    a,b,T,z=q.symbols("a b T z")
    r=a+b
    x=(1-b)*z
    gap=2*x*(1-T)+2*z*(1-z)+(x-z)**2
    integral=q.integrate(gap.subs(T,a+(1-r)*z),(z,0,1))*(1-r)
    integral+=q.integrate(1-T**2,(T,1-b,1))
    assert q.expand(3*integral-P(a,b)) == 0
    print("SymPy",q.__version__,"integrated operating cost:",q.expand(3*integral))


def sale_test():
    rng=np.random.default_rng(34871)
    most=0
    for _ in range(120):
        m=7
        n=6
        a=rng.random((m,n))*.25
        b=rng.random((m,n))*(.25-a)
        w=np.cumprod(1-a-b,axis=1)
        W=np.column_stack([np.ones(m),w[:,:-1]])
        left=(W*a).sum(1)
        right=left+w[:,-1]
        avg=left/(1-w[:,-1])
        assert np.min((W*P(a,b)).sum(1)-(1-w[:,-1])*C(avg))>-1e-10
        # A later customer has 47 discrete potential uses.
        p=rng.uniform(size=47)
        d0=np.minimum(p,1-p)
        distance=np.maximum(0,np.maximum(left[:,None]-p,p-right[:,None]))
        v=np.maximum(0,(d0**2-distance**2)/2)
        full=v.max(0).mean()
        price=np.array([full-np.delete(v,i,0).max(0).mean() for i in range(m)])
        for j in range(m+1):
            for S in combinations(range(m),j):
                gain=v[list(S)].max(0,initial=0).mean()-price[list(S)].sum()
                most=max(most,gain-(full-price.sum()))
                assert gain<=full-price.sum()+1e-12
                if j==m-1:
                    assert abs(gain-(full-price.sum()))<1e-12
    print("120 finite catalogs x 128 subsets, largest apparent profit from dropping",most)


def run():
    print("M sellers active worst_error mean_regret access_paid cost_increment buyer_net")
    for m in [64,4,1]:
        for M in [.5, .5625, .75,1,2,4,8,16,32,64,100,512,4096,32768]:
            x=uniform(M,m)
            g=np.diff(np.r_[0,x,1])
            loss=sum(g**3)/24
            rev=np.sum(3*M*g[:-1]*g[1:]*(g[:-1]+g[1:]))/24
            cost=np.sum(C(x)-C(1))/24
            net=M*(1/24-loss)-rev
            assert net>=-1e-8 and rev>=cost-1e-8
            print("%7g %2d %2d %.8f %.8f %.8f %.8f %.8f" %
                  (M,m,len(x),g[0]/2,loss,rev,cost,net))
            if M in (1,8,64,512):
                print(x)
    for k in (1,2,4,5,8,16,64):
        A=1-.75**k
        print("full-strength onset",k,9/(16*A**2))


if __name__=="__main__":
    symbolic()
    sale_test()
    run()
