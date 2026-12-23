"""P7-C012 · Codex GPT-6. Design genuine report refinements with decision margins."""
import numpy as np
from matching import solve, bid, bill, gain, match


def order(p,q,a,b,c,m):
    n=len(p)
    # variables: probabilities stacked decline-decline, decline-take,
    # take-decline, take-take. Restrict all positive reports.
    gap=q*(b-c)
    lower=gap+m*q
    upper=-gap+m*q
    dd,dt,td,tt=np.eye(4)
    limits=np.stack([np.kron(x,v) for x,v in
                     [(dd+dt,lower),(td+tt,upper),(dd,lower),(dt,upper),
                      (td,lower),(tt,upper)]])
    obj=np.kron([0.,-1.,1.,0.],p*(a-c))
    mass,h=solve(obj,A_ub=limits,b_ub=np.zeros(6),
                 A_eq=np.tile(np.eye(n),(1,4)),b_eq=np.ones(n),bounds=(0.,1.))
    k=mass.reshape(4,n).T
    return h,(k[:,::2]+k[:,1::2],k)


def balanced(m):
    """Mirror construction on the four locations, c=.5 and p as in transport.md.
    Make successor bids .5 ± m on old/changed groups. Residual claims get
    perfect reports. Good prior of owner conditional on hit location is 90%.
    """
    assert 0<=m<.5
    b=np.array([1.,1.,0.,0.])
    p=np.array([.45,.05,.45,.05])
    q=np.full(4,.25)
    # First acceptance parent carries (2-t) high, t low in quarter units.
    # Allocate t to low and t*(.5-m)/(.5+m) to high in its declining child.
    t=1.-2*m
    u=t*(.5-m)/(.5+m)
    k=np.array([[0.,0.,u,1.-u],
                [0.,t,0.,1.-t],
                [1.-u,u,0.,0.],
                [1.-t,0.,t,0.]])
    return p,q,b,.45*u-.05*t,(k[:,::2]+k[:,1::2],k)


def audit():
    for m in [.0001,.01,.02,.04,.06,.08,.10,.15,.2,.3,.35,.4]:
        p,q,b,h0,ch=balanced(m)
        h,oracle=order(p,q,b,b,.5,m)
        print(f'{m:6.4f}',*[f'{x:.6f}' for x in
                  [h,h0,gain(p,q,b,.5,ch),-gain(q,q,b,.5,ch),
                   gain(p,q,b,.5,ch,.15),gain(p,q,b,.5,ch,.5)]])
        assert h>=h0-1e-8
        assert abs(h0-gain(p,q,b,.5,ch,.99*m))<1e-7
        assert abs(h-gain(p,q,b,.5,oracle,.99*m))<1e-7
    gen=np.random.default_rng(712229)
    for _ in range(60):
        n=gen.integers(3,24)
        p,q=gen.dirichlet(np.ones(n)*2,size=2)
        a,b=gen.uniform(.05,.95,size=(2,n))
        c=(b.max()+b.min())*.5
        h,_=order(p,q,b,b,c,0.)
        assert np.isclose(h,match(p,q,b,c)[0])
        m=np.ptp(b)*.075
        for ai in (a,b):
            h,ch=order(p,q,ai,b,c,m)
            v=[bill(p,ai,k,bid(q,b,k),c,.9*m) for k in ch]
            assert abs(h-(v[0]-v[1]))<1e-7
            assert gain(q,q,b,c,ch,.9*m)<1e-7
    print('60 random problems checked')


if __name__=='__main__':audit()
