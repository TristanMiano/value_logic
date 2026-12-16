"""How many individual transactions does identifying a useful operation cost?"""
import numpy as np
from orientation import tilt

i,j=np.indices((3,3))
A=np.array([0,1,-1])[(j-i)%3]
B=np.array([0,1,-1])[(j+i)%3]
Y=np.array([0,1,-1])


def pair(m,h,linear):
    if linear:
        return sum((1+s*1.5*m*h[...,None])*(1+s*1.5*m*Y) for s in [-1,1])/54
    _,lam=tilt(m)
    z=1+2*np.cosh(lam)
    return np.cosh(lam*(h[...,None]+Y))/(3*z*z)


def stats(a,b):
    assert np.isclose(a.sum(),1) and np.isclose(b.sum(),1)
    # Symmetrized KL. The full and pair laws are exchanged by reflection.
    d=.5*((a-b)*(np.log(a)-np.log(b))).sum()
    h=.5*((np.sqrt(a)-np.sqrt(b))**2).sum()
    c=-np.log1p(-h)
    if c==0:
        return d,c,np.inf,np.inf
    return d,c,np.ceil(-.5*np.log(.36)/c),np.ceil(-np.log(.20)/c)


def full(m,linear=False):
    a,b=[pair(m,k,linear) for k in (A,B)]
    assert np.isclose((a*Y*(A-B)[...,None]).sum(),m**2)
    def visible(z):
        return np.stack([z[A==v].sum(0) for v in Y])
    marginal=stats(a.sum(2),b.sum(2))
    if linear:
        assert np.allclose(a.sum(2),1/9) and np.allclose(b.sum(2),1/9)
        marginal=stats(a.sum(2),a.sum(2))
    w=np.asarray([stats(a,b),marginal,stats(visible(a),visible(b))])
    assert np.isclose(w[0,0],2*w[2,0])
    return w


def check():
    for m in [.001,.005,.01,.05,.10,.25,.5,.75]:
        a=full(m)
        if m<=.005:
            np.testing.assert_allclose(a[:,0]/m**4,[81/32,9/32,81/64],rtol=1e-4)
            np.testing.assert_allclose(a[:,0]/a[:,1],4,rtol=1e-4)
        print(m,'triple, pair, score and return')
        print(a)
        if m<.66:
            b=full(m,True)
            np.testing.assert_allclose(b[1,:2],0,atol=1e-14)
            if m<=.005:
                assert abs(b[0,0]/m**4-9/4)<1e-5
            if m>=.1:
                print('linear',b.round(6))
    print('Single-transaction likelihood and local constants passed.')


if __name__=='__main__':
    check()
