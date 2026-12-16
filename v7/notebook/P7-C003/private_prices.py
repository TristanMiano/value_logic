"""Read a history using binary choices on private offers. Codex (GPT-6)."""
from itertools import product
import numpy as np

from compile_values import GRID,N,shifts,BASE,H,ALPHA,chances,value,returns

# Valuation of an alternative with no delayed gain, for program y.
def cell(a,b,c):
    return int(np.ravel_multi_index(tuple(np.rint(4*np.array([a,b,c])).astype(int)),(5,5,5)))


EDGES = [(sum(s), cell(*s), cell(*(s+np.eye(3)[i])))
         for s in np.array(list(product([0,1],repeat=3)))
         for i in range(3) if s[i]==0]
J, LO, HI = np.array(EDGES).T


def probes(y, iters=10):
    # Prices of one additional certain beneficiary, no project earnings.
    # Elicit signs and break-even transfers on all directed cube edges.
    x = y[...,HI]-y[...,LO]
    l = -np.ones_like(x)
    u = np.ones_like(x)
    for k in range(iters):
        m = (l+u)/2
        l = np.where(x>m,m,l)
        u = np.where(x<m,m,u)
    estimates = .5*(l+u)
    prices = np.stack([estimates[...,J==k].mean(axis=-1)
                       for k in range(3)],axis=-1)
    z = np.maximum(0.,prices)
    mass = z.sum(axis=-1,keepdims=True)
    return prices,np.where(mass>0,z/np.maximum(mass,1e-14),1./3)


def transfer(y,t):
    return y[...,cell(.5,.5,t)]-y[...,cell(1,0,t)]


def equal(y):
    # Rotate who is held fixed and which person initially gets everything.
    keys = sorted(set((i,j) for i in range(3) for j in range(3) if i!=j))
    def price(t):
        a = []
        for i,j in keys:
            x = np.array([.5,.5,.5])
            z = np.zeros(3)
            x[i] = t
            z[i] = t
            z[j] = 1.
            a.append(y[...,cell(*x)]-y[...,cell(*z)])
        return np.stack(a,axis=-1)
    return price(0),price(1)


def panel_view(y,law):
    prices,guess = probes(y)
    low,high = equal(y)
    ell = low.mean(axis=-1)
    upper = high.mean(axis=-1)
    return dict(est=guess,price=prices,
                tv=.5*abs(guess-law).sum(axis=-1),
                bid=np.var(y,axis=-1)/2, first=ell,last=upper,
                flip=(ell<-.01)&(upper>.01),
                reverse=(ell>.01)&(upper<-.01),
                decrease=((y[...,HI]-y[...,LO])<-.02).mean(axis=-1),
                selected=(np.ptp(y,axis=-1)>0))


def check():
    for k,y in enumerate(chances()):
        m,pi = probes(y)
        assert np.allclose(m,np.eye(3)[k],atol=.0011)
        assert np.allclose(pi,np.eye(3)[k])
    rng = np.random.default_rng(77617)
    # Grid integral of each individual return relative to original.
    x = (np.arange(10001)+.5)/10001*2-1
    for _ in range(24):
        u=shifts(rng.normal(0,.11,(2,6)))
        t=shifts(rng.normal(0,.11,(2,6)))
        val = []
        for w,d in zip(u,t):
            assert np.ptp(w)<1
            action = x+w[:,None,None]-w[None,:,None]>0
            gain = ((action.astype(float)-(x>0))*
                    (x+d[:,None,None]-d[None,:,None])).mean()
            val.append(gain)
        assert abs(np.average(val,weights=[.2,.8])-returns(u,t))<.00009


if __name__=='__main__':
    check()
