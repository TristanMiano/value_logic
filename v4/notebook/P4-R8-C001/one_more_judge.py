"""How an inherited factual warrant changes the successor's market for task distinctions."""

from math import atanh, ceil, log

import numpy as np
from scipy.optimize import brentq


A=.3
SENSOR=2*A
FEE=.01
K=A*A/2
STEP=log(4)


def private(z):
    return K*z*z-FEE


def option(z):
    return np.maximum(0,private(z))


def after_key(z):
    # A signed sale arrives one half of the time. The other visits preserve the prior.
    mean=.5*option(z)
    for sign in (-1,1):
        p=(1+sign*SENSOR*z)/2
        post=(z+sign*SENSOR)/(1+sign*SENSOR*z)
        mean+=.5*p*option(post)
    return mean


def benefit(z,n):
    return private(z)+n*(after_key(z)-option(z))


def returns(n, seed, rescue=False, horizon=400):
    # A fair prior and symmetric jobs make conditioning on a positive startup clue enough.
    odds=log(seed/(1-seed))
    k=np.arange(-horizon-1,horizon+2)
    z=np.tanh((odds+k*STEP)/2)
    active=(benefit(z,n)>1e-12) | (rescue & (abs(z)<1e-12))
    p=.25*(1+SENSOR*z)*active
    q=.25*(1-SENSOR*z)*active
    income=np.where(active,private(z)+n*after_key(z),n*option(z))
    mass=(k==0).astype(float)
    flows=[]
    for _ in range(horizon):
        flows.append(float(mass @ income))
        updated=mass*(1-p-q)
        updated[1:] += mass[:-1]*p[:-1]
        updated[:-1] += mass[1:]*q[1:]
        mass=updated
    assert abs(mass.sum()-1)<3e-12
    return np.array(flows)


def main():
    for n in range(5):
        zn=brentq(lambda z: benefit(z,n),0,.7) if benefit(0.,n)<0 else 0.
        radius=2*atanh(zn)
        open_fraction=max(0,1-2*radius/STEP)
        print('followers, prior sign threshold, safe log-odds phase fraction, zero-prior gain',
              n, round(zn,7),round(open_fraction,7),round(float(benefit(0.,n)),7))
    for n in (1,2,3,4):
        high=returns(n,.8)
        low=returns(n,2/3)
        safe=returns(n,.8,rescue=True)
        crossing=np.flatnonzero(low.cumsum()>high.cumsum()+1e-10)
        print('followers, first cumulative weak-over-full crossing',n,int(crossing[0]+1) if len(crossing) else None)
        for t in (1,10,50,200):
            print(' visits',t,'full, coarser, full with rescue',
                  *(round(np.sum(a[:t]),6) for a in (high,low,safe)))
        assert np.all(safe.cumsum()>=low.cumsum()-1e-10)
    for n in range(5):
        flow=returns(n,.5,rescue=True,horizon=250)
        t=np.arange(len(flow))
        first=np.flatnonzero(flow.cumsum()>1e-12)[0]+1
        if flow[0]<0:
            def blocked(d):
                return np.dot(d**t, flow)
            root=brentq(blocked,0,.95)
            ceiling=(n+1)*(K-FEE)
            lower=brentq(lambda d:blocked(d)+ceiling*d**len(flow)/(1-d),0,.95)
            assert root-lower < 1e-9
        else:
            lower=root=0.
        print('followers, critical ownership discount, first positive finite prepaid horizon',
              n,round(root,8),first)
    # Renewal: after a paid zero-prior visit .5*.6 is the chance of a signed
    # departure never returning. A strong initial bit escapes without help with probability .6.
    for reliability in (.95,.99,.999):
        repairs=ceil(log((1-reliability)/.4)/log(.7))
        print('target / maximum rescued zero-prior dates / achieved',reliability,repairs,1-.4*.7**repairs)
    print('two-follower expected total rescue payment after the strong initial clue',
          (4/3)*(-benefit(0.,2)))


if __name__=='__main__':
    main()
