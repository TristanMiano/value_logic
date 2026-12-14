"""Origin vs midpoint prediction on the prelisted horizons."""
from math import log, exp, pi, sqrt, ceil
from scipy.optimize import brentq
from scipy.integrate import quad
import numpy as np
from numba import njit
from marker import parameters,grid


def metrics(tau,x,alpha):
    # Four local coefficients for review and control; no Bellman values.
    u=1-2*tau
    p=tau+u*x
    d=p*(1-p)
    D=u*(1-2*p)
    I=u*u/d
    def use(z,dz,ddz,base):
        q=z*z/(2*d)
        k=base+((6*z*dz*dz+3*z*z*ddz)/d
            -6*z*z*dz*D/d**2+z**3*(2*D*D/d**3+2*u*u/d**2))/6
        return q*I,k
    a,k=use(u*x*(1-x),u*(1-2*x),-2*u,1.)
    b,l=use(tau*(1-tau)*(1-2*x),-2*tau*(1-tau),0,0.)
    return np.array([(1-alpha)*a+alpha*b,(1-alpha)*k+alpha*l,
                     (1-alpha)*a,(1-alpha)*k])


def ratio(s):
    # F(s)/s from binary Gaussian channel
    if s<1e-4:
        return .125-s/64+s*s/384
    if s>500:
        return log(2)/s
    g=lambda z: np.logaddexp(0.,-s/2-sqrt(s)*z)*exp(-.5*z*z)/sqrt(2*pi)
    return (log(2)-quad(g,-11.,11.,epsabs=2e-14,epsrel=5e-14)[0])/s


def first(m,alpha,midpoint):
    tau,h=map(float,parameters(m))
    a,k,b,l=metrics(tau,h/2 if midpoint else 0.,alpha)
    def delta(t):
        return k*ratio(t*a*h*h)-l*ratio(t*b*h*h)
    assert delta(0)>0
    last=0
    for j in range(48):
        t=2**j
        if delta(t)<0: return brentq(delta,last,t)
        last=t
    return np.nan


@njit
def curve(p,q,a,n):
    k=len(p)//2+1
    x=np.zeros(len(p)+6)
    y=x.copy()
    out=np.zeros(n+1)
    for t in range(1,n+1):
        for j in range(len(p)):
            i=j+1
            d=x[i]-p[j]*x[i+5]-(1-p[j])*x[i-1]
            y[i]=x[i]+a[j]-q[j]*d-d*d/2
        x,y=y,x
        out[t]=x[k]
    return out


def compare(m,alpha,n,width):
    p,q,a=grid(m,width)
    def cost(b):
        wt=np.array([1-alpha,b])
        return curve(p,wt@q,wt@a,n)
    return cost(alpha)-cost(0.)


def cases():
    for alpha in [.25,.5]:
        for m in [4,8,16,32,48,64,80,128]:
            if alpha==.5 and m in [4,64]: continue
            yield m,alpha


if __name__=="__main__":
    print("share m origin middle first-strict origin-err% middle-err% through multiple-signs? edge margins grid sensitivity")
    for m,alpha in cases():
        pred=np.array([first(m,alpha,a) for a in [False,True]])
        n=min(500000,max(256,ceil(1.25*np.nanmax(pred))))
        d=compare(m,alpha,n,26)
        if d.min()>=0:
            n=500000
            d=compare(m,alpha,n,26)
        ix=np.nonzero(d<0)[0]
        j=int(ix[0]) if len(ix) else 0
        many=np.count_nonzero(np.diff(np.sign(d[1:])))>1
        err=(pred/j-1)*100 if j else [np.nan,np.nan]
        wider=compare(m,alpha,n,36)
        print(alpha,m,*["%.4f"%x for x in pred],j,*["%.3f"%x for x in err],n,many,
              "%.4g %.4g"%(d[j-1],d[j]),np.max(np.abs(d-wider)),flush=True)
        assert np.array_equal(np.sign(d),np.sign(wider))
