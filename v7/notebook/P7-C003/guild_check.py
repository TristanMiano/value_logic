"""Different calculation from the piecewise steps, plus exact checks."""
from fractions import Fraction as Q
import numpy as np
import sys
from pathlib import Path
from guild import play,founding,assess,share,SIGNS
from measure import table


def integral(r,u,i,x,p,h,f,c,founder,locked):
    # Integrate each action separately. Uniform density times a linear
    # payoff gives interval length times the value at the midpoint.
    r,u,q=r/5,u/5,x/5
    criterion=u[i] if founder else r[i]
    act=.5*(1+q)*(criterion-(q-1)/2)-.5*(1-q)*(criterion-(q+1)/2)
    own=act.mean()-.5-.5*c*(q*q).mean()
    denom=len(r)-1
    sell=buy=0.
    for j in range(len(r)):
        if j==i:
            continue
        gross=(r[j]*criterion).mean()
        future=(r[j]*q).mean()
        client=((u[j] if locked else r[j])*q).mean()
        for k in (0,1):
            cut=client if k else future
            high=min(cut,p+h)
            if high<=p-h:
                continue
            if k:
                sell+=f*(high-p+h)/(2*h*denom)
            elif not locked:
                buy+=(high-p+h)*(gross-(high+p-h)/2)/(2*h*denom)
    return np.array([own,buy,sell])


def threshold(z):
    e=SIGNS[1]
    L=-int(z@e)
    D=int(z@z)
    P=sum(int(z@SIGNS[k])**2 for k in (2,4))
    return (Q(11*D,4*L)+Q(3*L*L+4*P,200*L)) if L>0 else None


def checks():
    rng=np.random.default_rng(176410)
    u=founding()
    for _ in range(256):
        r=rng.integers(-5,6,u.shape,dtype=np.int32)
        i=int(rng.integers(12))
        q=rng.integers(-5,6,16,dtype=np.int32)
        theta=(rng.uniform(-.75,.75),rng.uniform(.1,1.3),rng.uniform(.1,5.),
               rng.uniform(0.,.2),bool(rng.integers(2)),bool(rng.integers(2)))
        a=assess(r,u,i,q,5,*theta)
        b=integral(r,u,i,q,*theta)
        assert max(abs(a-b))<1.e-11
    z=-np.eye(16,dtype=np.int32)[0]
    assert threshold(z)==Q(561,200)
    z[6]=-1
    assert threshold(z)==Q(139,50)
    count=0
    for _ in range(300):
        d=np.clip(u[0]+rng.integers(-2,3,16,dtype=np.int32),-5,5)-u[0]
        t=threshold(d)
        if t is None:
            continue
        assert t>=Q(139,50)
        params=(5,0.,1.,float(t),0.,False,False)
        first=assess(u,u,0,u[0],*params)
        second=assess(u,u,0,u[0]+d,*params)
        assert abs(sum(first)-sum(second))<1.e-11
        count+=1
    assert count>=60
    print('piecewise checks',256,'break-even',count)


if __name__=='__main__':
    checks()
