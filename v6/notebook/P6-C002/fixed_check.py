"""Direct enumeration and numerical optimizer for Results 161-163."""
import numpy as np


def gains(p,t,v,z):
    return p*np.maximum(v,t)+(1-p)*np.maximum(z,t)-np.maximum(t,p*v+(1-p)*z)


def trial(seed=917,n=2048):
    g=np.random.default_rng(seed)
    maxerr=0.
    for _ in range(n):
        k=g.integers(2,21)
        p=g.dirichlet(np.ones(k))
        alpha=np.minimum(p,1-p)
        a,b=alpha.min(),alpha.max()
        t=a/(a+1-b)
        s=a*(1-b)/(1-b+a)
        # Max over all possible one-marker endpoint prices using both directions.
        fees=np.append(np.linspace(0,1,203),t)[:,None]
        opt=np.maximum(gains(p,fees,1.,0.),gains(p,fees,0.,1.))
        assert abs(opt.min(1).max()-s)<1.e-12
        r=np.minimum(alpha*(1-t),t*(1-alpha))
        assert np.allclose(r,opt[-1])
        x=g.random(k)
        bill=gains(p,p,p+(1-p)*x,0.)
        assert np.allclose(bill,p*(1-p)*x,atol=5.e-15,rtol=0)
        v1=t+x*np.minimum(1-t,(1-p)*t/p)
        v2=t-x*np.minimum(t,(1-p)*(1-t)/p)
        val=np.where(p<=.5,gains(p,t,v1,0.),gains(p,t,v2,1.))
        assert np.allclose(val,r*x)
        maxerr=max(maxerr,abs(val-r*x).max())
        lo,hi=0*r,r
        for d in range(1,15):
            half=(hi+lo)*.5
            lo,hi=np.where(val>=half,half,lo),np.where(val<half,half,hi)
            assert np.max(abs((lo+hi)/2/r-x))<=2**(-d-1)+1.e-8
    print(n,'unequal report laws, common offers, max price discrepancy',maxerr)


if __name__=='__main__':
    trial()
