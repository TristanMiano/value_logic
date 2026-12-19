"""Alternative finite calculations of voluntary succession. No fitted data."""
import numpy as np
from scipy.sparse.csgraph import shortest_path
from succession_ring import gain,elections,menu,graph,paths,repeat


def prices(x,v,p):
    # Explicitly enumerate orders, outcome lotteries, and integrate bids directly.
    payoff=np.zeros((len(x),len(x)))
    for i in range(3):
        for j in range(3):
            a,b=(1-p)*v[:,i]+p*v[:,(i+1)%3],(1-p)*v[:,j]+p*v[:,(j+1)%3]
            t=x[:,i]-x[:,j]
            payoff+=((a-b)[:,None]*(t+4)-(t*t-16)*.5)/72
    return payoff-np.diag(payoff)[:,None]


def witness(g,toll):
    d=shortest_path((g>toll).astype(float))
    cycles=d[(g>toll).T]+1
    return 0 if not np.isfinite(cycles).any() else cycles.min()


def verify():
    rng=np.random.default_rng(401)
    for p in (.4,.5,.6,.8):
        for norm in ('unit','common','strength','floor'):
            x=rng.normal(size=(2,26,3))
            u,v=menu(x-x.mean(-1,keepdims=True),norm)
            cost=.004
            a,b=prices(u,u,p),prices(u,v,p)
            g=gain(u[None],p)
            assert np.allclose(g[0],a,atol=1.e-12)
            assert witness(a,cost)==graph(g,cost,len(u))[0]
            best=np.argmax(a-np.ones_like(a)*cost+np.eye(len(u))*cost,axis=1)
            assert np.array_equal(best,elections(g,cost)[0])
            cycle=[]
            support=[]
            for start in range(26):
                seen=[]
                at=start
                while at not in seen:
                    seen.append(at)
                    at=best[at]
                loop=seen[seen.index(at):]
                cycle.append(len(loop)>1)
                support.append(min(b[j,best[j]] for j in loop)>cost)
            assert np.isclose(np.mean(cycle),paths(u[None],g,26)['infinite'][0])
            assert np.isclose(np.mean(support),repeat(u[None],v[None],g,p,0.,cost)['mutual'][0])
    # Test the change of threshold on regular polygons, choosing orientation freely.
    for p in (.2,.4,.5,.6):
        for n in range(2,21):
            u=np.cos(2*np.pi*(np.arange(n)[:,None]/n+np.arange(3)/3))
            actual=witness(prices(u,u,p),1.e-10)>0
            required=np.sqrt(3)*p/2/np.tan(np.pi/n)>1-1.5*p+1.e-9
            assert actual==required
    print('Order and fee enumeration, successor maps, shortest cycles and polygon thresholds agree.')


if __name__=='__main__':verify()
