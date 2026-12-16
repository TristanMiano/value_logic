"""The population mass of evidence whose signs are almost balanced."""
from math import exp,cosh,factorial
import numpy as np
from orientation import tilt


def frequencies(n,m):
    p,lam=tilt(m)
    Z=1+2*cosh(lam)
    row=np.ones(1,dtype=object)
    for _ in range(n):
        row=np.convolve(row,np.array([1,1,1],object))
    k=np.arange(-n,n+1)
    base=np.asarray(row,dtype=float)*np.cosh(k*lam)/Z**n
    uniform=np.asarray(row,dtype=float)/(3.**n)
    assert np.isclose(sum(base),1) and np.isclose(sum(uniform),1)
    assert np.isclose((k*base).sum(),0,atol=1e-10)
    print(n,'ties, one either sign, <=1, density ratio at one')
    for arr in (base,uniform):
        print(arr[n],2*arr[n+1],arr[n-1:n+2].sum())
    print(base[n+1]/uniform[n+1])
    if n==32:
        a=2*cosh(lam)/Z**n
        b=a*factorial(n)/(factorial(15)*factorial(14)*factorial(3))
        print('two orders with minority last then three ties, all permutations',a,b)
        assert a<b<2*base[n+1]
        margin=.4*m*np.tanh(lam)
        print('least positive side advantage and least absolute purchase margin',
              margin,min(.12,margin-.12))
        print('largest expected loss confined to abs sum one',margin*2*base[n+1])


def check():
    for n in [8,16,32,64]:
        frequencies(n,.5)
    g=np.random.default_rng(20189)
    for _ in range(100):
        x,y,z=g.uniform(-.2,.2,3)
        r=lambda a:(a-z)**2/.8
        assert np.isclose(.5*(r(x)+r(y))-r(.5*(x+y)),(x-y)**2/3.2)


if __name__=='__main__':
    check()
