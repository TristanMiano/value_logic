"""Numerical checks of profile slopes, finite-error constants and labeled folds."""
import numpy as np


def values(x,t):
    return np.maximum(t[:,None],x).mean(axis=1)-np.maximum(t,x.mean())


def check():
    rng=np.random.default_rng(6128)
    ok=0
    for k in range(2,12):
        for _ in range(300):
            x=np.sort(rng.random(k))
            y=np.sort(np.clip(x+rng.normal(size=k)*rng.uniform(.001,.20),0.,1.))
            t=np.unique(np.r_[x,y,x.mean(),y.mean(),0.,1.])
            p,q=values(x,t),values(y,t)
            err=max(abs(p-q))
            assert max(abs(p-values(x[::-1],t)))<1.e-12
            assert abs(p.max()-.5*abs(x-x.mean()).mean())<1.e-12
            if min(max(p),max(q))>err+1.e-9:
                assert abs(x.mean()-y.mean())<=k*err+1.e-12
                assert max(abs(x-y))<=5*k*err+1.e-12
                ok+=1
    def encode(d):
        x=np.clip(-d/.2,0.,1.)
        a=np.pi*(x*x*(3.-2.*x))
        return np.array([.5,d*np.cos(a),d*np.sin(a)])
    for d in np.linspace(-.49,.49,491):
        t=np.linspace(0,1,100)
        p=values(np.array([.5-d,.5+d]),t)
        a=encode(d)
        assert np.allclose(p,.5*np.maximum(0,np.linalg.norm(a[1:])-abs(t-a[0])))
        if abs(d)>.20:
            assert np.allclose(a,encode(-d))
    print('3000 profiles;',ok,'passing height precondition; 491 fold tests')


if __name__=='__main__':
    check()
