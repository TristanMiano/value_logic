"""Exact summation over possible quotes, independently of the decoder."""
import numpy as np
from quotient import decode,design


def check():
    rng=np.random.default_rng(445301)
    for b in (2,4,8,32,64,144):
        n=2*b
        x=np.arange(n+1)-b
        t=x/b
        for case in range(12):
            w=rng.dirichlet(np.ones(n+1))
            if case==0:
                w[:]=0
                w[b]=1.
            for opt in (True,False):
                if opt:
                    q,p=design(w,0.,1.e-8)
                else:
                    q,p=design(rng.random(n+1))
                # Each row decodes one value under all possible prices.
                u=p.cumsum()-p/2
                report,var=decode(np.repeat(x,n),b,np.tile(u,len(x)),q,p)
                g=report.reshape(len(x),n)
                avg=g@p
                np.testing.assert_allclose(avg,t,atol=1.e-10)
                actual=((g-t[:,None])**2)@p
                np.testing.assert_allclose(actual,var[::n],atol=1.e-9)
                z=np.maximum(0.,1.-np.cumsum(w[:-1]))
                prior=w@t
                ideal=np.sum(np.sqrt(z*(1.-z)))/b
                minim=ideal**2-w@(t-prior)**2
                if opt:
                    np.testing.assert_allclose(actual@w,minim,atol=1.e-6)
                else:
                    assert actual@w>=minim-1.e-9
                # Direct second-moment decomposition for misspecified prices.
                e=(w@g-prior)
                val=p@(e*e)+(z*(1-z)/p).sum()/b**2-w@(t-prior)**2
                np.testing.assert_allclose(actual@w,val,atol=1.e-7)
    print('144 price codes, unbiasedness, variance decomposition and limiting bounds checked')


if __name__=='__main__':
    check()
