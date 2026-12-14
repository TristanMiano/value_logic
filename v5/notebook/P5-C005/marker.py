"""Market parameters and lifetime prices. See marker_plan.md."""
from fractions import Fraction as F
from math import log, log1p, sqrt, ceil

import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.special import expit
from scipy.linalg import solve_banded

# Fractions of flag and error clients. Any rest is the neutral control.
ROLES = {"ordinary":(1.,0.), "review":(.75,.25), "control":(.75,0.),
         "more":(.5,.5), "error":(0.,1.)}


def parameters(m):
    r=1+F(1,m)
    tau=1/sum(r**i for i in range(6))
    h=(r**5-1)*tau/(1-2*tau)
    assert 0<h<=F(1,4) and 0<tau<=F(1,4)
    assert (1-r**5*tau)*r==1-tau
    return tau,h


def times(p,q):
    # Exact polynomial arithmetic on low degrees.
    z=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            z[i+j]+=x*y
    return z


def gap_coeff(m,err):
    # Divide Jensen gap of z^3/[6p(1-p)] exactly by x(h-x), clearing denominator.
    t,h=parameters(m)
    u=1-2*t
    D=times([t,u],[1-t,-u])
    z=[t*(1-t),-2*t*(1-t)] if err else [0,u,-u]
    z3=times(times(z,z),z)
    def value(x):
        return sum(v*x**i for i,v in enumerate(z3))/sum(v*x**i for i,v in enumerate(D))
    prod=times(D,[value(0),(value(h)-value(0))/h])
    diff=[-a for a in z3]
    for i,a in enumerate(prod):
        diff[i]+=a
    quot=[F(0)]*(len(diff)-2)
    for j in range(len(diff)-1,1,-1):
        quot[j-2]=-diff[j]
        diff[j-1]+=h*diff[j]
    assert diff[1]==diff[0]==0
    return [float(x/6) for x in quot]


def grid(m,width=40):
    # Bounds on log odds. At exit we can charge a small oracle correction.
    n=ceil(width/log1p(1/m))
    ell=np.arange(-n,n+1)*log1p(1/m)
    w,v=expit(ell),expit(-ell)
    tau,h=map(float,parameters(m))
    x=h*w
    p=tau+(1-2*tau)*x
    denom=p*(1-p)
    z0=(1-2*tau)*x*(1-x)
    z1=(1-2*x)*tau*(1-tau)
    q=np.stack([z0*z0/(2*denom), z1*z1/(2*denom)])
    a=np.stack([.5+Poly(gap_coeff(m,False))(x)/denom,Poly(gap_coeff(m,True))(x)/denom])*h*h*w*v
    assert np.all(a>=0)
    return p,q,a


def system(p):
    # I-P with absorbing boundaries, jump +5 on a one and -1 on a zero
    band=np.zeros((7,p.size))
    band[5]=1.
    band[6,:-1]=p[1:]-1
    band[0,5:]=-p[:-5]
    return band


def apply(p,x):
    return x-np.pad(x,(1,5))[6:]*p-(1-p)*np.pad(x,(1,5))[:-6]


def totals(p,values):
    sol=solve_banded((1,5),system(p),values)
    # Floating residual check
    for a,b in zip(np.atleast_2d(sol.T),np.atleast_2d(values.T)):
        assert np.max(np.abs(apply(p,a)-b))<2e-11
    return sol[len(p)//2]


def series(m,width=54):
    t,h=map(float,parameters(m))
    p,qj,aj=grid(m,width)
    result={}
    for name,roles in ROLES.items():
        q,a=np.array(roles)@qj,np.array(roles)@aj
        c=2*a/(np.sqrt(q*q+2*a)+q)
        # Inspect which jobs account for regret. When the premium c is
        # identical, added purchase regret per opportunity is c²/2.
        flag=roles[0]*(aj[0]+c*c/2)/(q+c)
        r,free,fg=totals(p,np.stack([c,a,flag],axis=1))
        greedy=totals(p,a/q) if roles[1] else float("inf")
        result[name]=dict(total=r,myopic=greedy,free=free,flag=fg)
    return result


def asymptotic(m):
    t,h=map(float,parameters(m))
    I=(1-2*t)**2/(t*(1-t))
    return (4/(I*h), 2*(1-.25*(2+t*(1-t))/3)*log(2)/(.25*(1-2*t)**2))


if __name__=="__main__":
    print("m noise h lifetime: ordinary control review more; review-only: myopic free flag; separate; limiting formulas")
    for m in [4,8,16,32,64,128,256]:
        t,h=map(float,parameters(m))
        r=series(m)
        ref=series(m,64)
        err=max(abs(ref[k]["total"]-v["total"]) for k,v in r.items())
        assert err<2e-8,err
        print(m, *["%.8g"%x for x in [t,h,*[r[k]["total"] for k in ("ordinary","control","review","more")],
            *[r["review"][k] for k in ("myopic","free","flag")],
            r["ordinary"]["total"]+r["error"]["total"],*asymptotic(m)]])
