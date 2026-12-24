"""Check the explicit solution by direct Bellman substitution, quadrature and linear systems."""
from itertools import product
import numpy as np
from scipy.integrate import quad
from solve import gains,solve,timeline,pay


def option(value,c,flat):
    if flat:
        return max(value-c,0.)
    return quad(lambda fee:max(value-fee,0.),c,.5,points=[value],epsabs=1e-14)[0]/(.5-c)


def check(k,theta,h,lam,flat,late):
    c = lam/k
    z = gains(k,theta)
    t,w,r = solve(z,h,c,flat,late)
    beta = h/(h+1)
    v = t*(h+1)
    assert np.all(np.diff(v[1:])<=2e-9)
    P = np.zeros((k,k))
    P[0,0] = 1
    buy = (w>c).astype(float) if flat else np.maximum(0,(w-c)/(.5-c))
    post = ((r>late+1.e-13)&(late>=0))*(1-buy)/k
    for m in range(1,k+1):
        # Direct enumeration over hidden exception and queried names.
        y = np.full((m,k),.5+1.5*theta/(k-1))
        ii = np.arange(m)
        y[ii,ii] = .5-1.5*theta
        assert abs(y.mean()-.5)<1e-12
        val = y.mean(0)
        today = np.mean([quad(lambda s:max(0,v-s),0.,1.,points=[v])[0] for v in val])-.125
        assert abs(today-z[m])<1e-11
        if m==1:
            advice = beta*v[1]
        else:
            advice = beta*(v[1]+(m-1)*v[m-1]+(k-m)*v[m])/k
        ordinary = beta*v[m]
        if late>=0:
            ordinary += max(0,beta*(v[1]-v[m])-late)/k
        assert abs(w[m]-(today+advice-ordinary))<1e-9
        bellman = ordinary+option(today+advice-ordinary,c,flat)
        assert abs(v[m]-bellman)<1e-9
        if m>=2:
            row = P[m-1]
            row[0] += buy[m]/k+post[m]
            row[m-2] += buy[m]*(m-1)/k
            row[m-1] += 1-buy[m]*m/k-post[m]
    assert np.max(abs(P.sum(1)-1))<1e-11 and P.min()>-1e-11
    if theta==1:
        price = timeline(k,lam,h,flat,late)
        # Geometric time to last date. Distributions just before decisions.
        A = np.linalg.inv(np.eye(k)-beta*P)
        assert np.isclose(price[-3],(1-beta)*A[-1,0],atol=1e-8)
        assert np.isclose(price[-2],beta*A[-1,1:]@post[2:],atol=1e-8)
        assert np.isclose(price[-4],A[-1,1:]@buy[2:],atol=1e-8)


if __name__=='__main__':
    n = 0
    for k,h,lam,theta,flat in product((4,7,16,32),(.01,1,60,1000,1.e5),
                                  (.1,.25,.5),(.1,.45,1.),(False,True)):
        for c in (-1.,lam/k,2*lam/k,.1):
            check(k,theta,h,lam,flat,c)
            n += 1
    print(n,'price and horizon checks passed.')
