"""Finite recursive valuations, informative changes of practice and context-dependent grounding."""
from fractions import Fraction as Q
from itertools import product

import numpy as np
from scipy.optimize import linprog


def spectral(m):
    return max(abs(np.linalg.eigvals(m)))


def uniform_dollar_certificate(rows):
    n,menus,_=rows.shape
    current=np.zeros(n,dtype=int)
    for _ in range(menus**n+1):
        actual=rows[np.arange(n),current]
        h=np.linalg.solve(np.eye(n)-actual,np.ones(n))
        vals=1.+rows@h
        more=vals.argmax(axis=1)
        if (vals.max(axis=1)<=h+1e-9).all():
            assert np.min(h)>0 and np.max((rows@h)/h[:,None])<1.
            return h
        current=np.where(vals.max(axis=1)>h+1e-9,more,current)
    raise AssertionError("a strictly improving policy was repeated")


def uniform_examples():
    rng=np.random.default_rng(60719)
    stable=0
    for _ in range(120):
        n,menus=3,3
        rows=rng.gamma(1.3,.22,(n,menus,n))
        sels=list(product(range(menus),repeat=n))
        rates=[spectral(rows[np.arange(n),list(p)]) for p in sels]
        if max(rates)<1:
            h=uniform_dollar_certificate(rows)
            stable+=1
            reward=rng.normal(size=(n,menus))
            fixed=np.max([np.linalg.solve(np.eye(n)-rows[np.arange(n),list(p)],
                                          reward[np.arange(n),list(p)]) for p in sels],axis=0)
            assert np.allclose(fixed,(reward+rows@fixed).max(axis=1))
        a=(rows-np.eye(n)[:,None,:]).reshape(n*menus,n)
        lp=linprog(np.zeros(n),A_ub=a,b_ub=-np.ones(n*menus),bounds=(0.,None),method="highs")
        assert lp.success==(max(rates)<1.)
    print("120 three-self, three-edit menus checked across all selectors and with LP;",stable,"stable")


def routes():
    d=Q(4,5)
    k=np.array([[1,1,-d,-d],[-d,0,1,0],[0,-d,0,1]],dtype=object)
    contrast=np.array([Q(1),-Q(1),d,-d])
    reward=np.array([Q(4,100),Q(1,100),Q(8,100),Q(-2,100)])
    assert np.all(k@contrast==0)
    for potential in ([10,-2,5],[-5,3,1],[0,2,3]):
        assert contrast@(reward+k.T@potential)==contrast@reward
    print("two-step internal WTP and permanent repeated-route WTP",contrast@reward,
          contrast@reward/(1-d*d))
    m=np.array([[0.,2.],[.4,0.]])
    G=np.linalg.inv(np.eye(2)-m)
    r=np.array([.2,.05])
    val=G@r
    assert np.allclose(np.eye(2)-np.linalg.inv(G),m)
    print("recursive values, standing-bonus responses",val,G.tolist())
    # A partially observed common perturbation leaves an unobserved contrast.
    a=np.array([[.18,.40],[.22,.19]])
    g=np.linalg.inv(np.eye(2)-a)
    g2=g+.05*np.array([[1.,-1.],[.5,-.5]])
    a2=np.eye(2)-np.linalg.inv(g2)
    assert (a2>0).all() and spectral(a2)<1 and np.allclose(g@np.ones(2),g2@np.ones(2))
    print("same combined-bonus response, distinct separate-bonus responses",g@np.ones(2),
          g[:,0],g2[:,0])


def changing_context():
    rng=np.random.default_rng(729844)
    for switch in (0.,.10,.25,.40,.50,.90):
        move=np.array([[switch,1-switch],[1-switch,switch]])
        gain=np.array([2.,.4])
        m=gain[:,None]*move
        state=np.zeros(2)
        for _ in range(100):
            state=1.+m@state
        exact=state.mean()
        high=rng.random(20000)<.5
        a=np.ones(len(high))
        value=np.zeros(len(high))
        for _ in range(100):
            value+=a
            a*=np.where(high,2.,.4)
            high=np.where(rng.random(len(high))<switch,high,~high)
        print("context change, spectral radius, infinite mean when finite, 100-term exact mean and sampled median/99th",
              switch,spectral(m),np.linalg.solve(np.eye(2)-m,np.ones(2)).mean() if switch<.25 else "infinite",
              exact,np.quantile(value,[.5,.99]))
    desired=.95
    uniform=1.-desired/1.2
    for s in (.50,.65,.80,1.):
        q=(1.2-desired)/(.2+.8*s)
        matrix=np.diag([1.-q*s,1.-q*(1.-s)])@np.array([[1.,1.],[.2,.2]])
        assert np.isclose(spectral(matrix),desired)
        print("accuracy, check chance on classified-high, fraction of offered work checked, "
              "break-even context fee",s,q,q/2.,uniform-q/2.)


if __name__=="__main__":
    uniform_examples()
    routes()
    changing_context()
