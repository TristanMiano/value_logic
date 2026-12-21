"""Exact selected-sale regression and iterative checks. P7-C009."""
from fractions import Fraction as Q
from itertools import product
import math
import numpy as np


def fit(p,k,tau,delta,mix,j,z,direct=0,over=0):
    """Fit two lines to population data in the stamp example, independent of formula."""
    low = (1-delta)/2
    pieces = []
    for action in (-1,1):
        probs = [0]*5
        for x in (-1,0,1):
            r = max(-k,min(k,(j+z*x)/tau))*(1-over)
            mass = (p/2 if x else 1-p)*(1+action*r)/2
            y = low+delta*x*x+action*direct*x
            for i,feature in enumerate([1,x,x*x,y,y*x]):
                probs[i] += mass*feature
        u,v,w,q,b = probs
        pieces.append(((q*w-v*b)/(u*w-v*v),(u*b-q*v)/(u*w-v*v)))
    a,c = ((hi-lo)/2 for lo,hi in zip(*pieces))
    return (1-mix)*a,(1-mix)*c+mix*direct


def verify():
    laws=0
    for p,k,delta,mix,tau in product((Q(1,4),Q(1,2),Q(3,4)),(Q(4,5),Q(2,3)),
                                    (Q(2,3),Q(1,3)),(Q(0),Q(2,5)),
                                    (Q(1,5),Q(1,3),Q(1,2))):
        C = (1-mix)*(1-p)*delta
        for z,intervene,d in product((Q(0),Q(1,25),Q(-1,25),Q(1),Q(-1)),
                                     (Q(0),Q(1,20),Q(4,5)),(Q(0), Q(1,10))):
            j1,z1 = fit(p,k,tau,delta,mix,Q(0),z,d,intervene)
            rho = (1-intervene)*max(-k,min(k,z/tau))
            assert j1==0 and z1==d+C*rho/(1-p*rho*rho)
            laws+=1
    print(laws,'exact population changes')
    p,k,delta,mix = Q(1,4),Q(4,5),Q(3,5),Q(1,3)
    C = (1-mix)*(1-p)*delta
    tau=C/5
    z_star = C*k/(1-p*k*k)
    z = C*k/(1-p*p*k*k)
    for sign in (-1,1):
        assert fit(p,k,tau,delta,mix,0,sign*z_star)==(0,sign*z_star)
        for v in (-1,1):
            assert fit(p,k,tau,delta,mix,v*p*z,sign*z)==(-v*p*z,sign*z)
    print('stable customs and two cycles checked',float(z_star),float(z))
    # A numerical check of the sharpness construction, including the large
    # imbalance region. The response has no action effect.
    for k in np.arange(.01,1.,.01):
        t = max(0.,2*k*k-1)
        high = (1+math.sqrt(t)/k)/2
        rows = [(a,(high if s>0 else 1-high)*(1+a*k*s)/2,.5+.25*k*s)
                for a,s in product((-1,1),repeat=2)]
        a,w,y=np.array(rows).T
        X=np.stack([np.ones(4),a],1)
        _,v=np.linalg.solve(X.T@(w[:,None]*X),X.T@(w*y))
        err = math.sqrt(w@(y-(w@y))**2)
        exact = 1/(2*math.sqrt(1-k*k)) if t else k
        assert math.isclose(v/err,exact,abs_tol=1e-10)
    print('constant sharp on 99 overlaps')


if __name__ == '__main__':
    verify()
