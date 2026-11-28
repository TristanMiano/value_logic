"""Stable, delayed and unit-transported updates of an internal value weight."""
from math import atanh, cosh, exp, log, pi, sin, sinh, tanh
from statistics import mean
from random import Random
import numpy as np


def share(z):
    return (1+tanh(z/2))/2


def track(x0, rounds, gain, fresh, benefit, crowding, prestige, delay=0, transport=False, noise=0):
    """Track log odds of devoting the next unit of effort to practice A."""
    z = [log(x0/(1-x0))]
    rng = Random(4518)
    for t in range(rounds):
        old = z[max(0,t-delay)]
        latest = z[-1]
        beta = (1-fresh)*prestige-fresh*crowding
        delta = fresh*benefit+beta*tanh(old/2)
        if transport:
            delta += beta*(tanh(latest/2)-tanh(old/2))
        if noise:
            delta += noise*(1 if rng.randrange(2) else -1)
        z.append(latest+gain(t)*delta)
    return [share(v) for v in z]


def two_cycle(K):
    low,high = 0,K/2
    for _ in range(100):
        mid = (low+high)/2
        if K*tanh(mid/2)>2*mid:
            low=mid
        else:
            high=mid
    return (low+high)/2


def roots(gain,delay):
    # Characteristic polynomial t^(d+1)-t^d+gain
    coeff = np.zeros(delay+2)
    coeff[0]=1
    coeff[1]=-1
    coeff[-1]+=gain
    return np.roots(coeff)


def main():
    for K in (3.0,4.0,5.0,8.0):
        run = track(.6,6000,lambda t:K,1,0,1,0)
        print("constant gain",K,"tail range and realized task utility",min(run[-60:]),max(run[-60:]),
              mean(x*(1-x) for x in run[-60:]))
        if K>4:
            u=two_cycle(K)
            assert abs(2*u-K*tanh(u/2))<1e-10 and abs(1-2*u/sinh(u))<1
            assert abs(max(run[-60:])-share(u))<1e-10
    for d in (0,1,2,4,8):
        cap=2*sin(pi/(4*d+2))
        assert max(abs(roots(cap*.999,d)))<1 and max(abs(roots(cap*1.001,d)))>1
        print("delay, critical linear gain",d,round(cap,7))
    for d,correct in [(0,False),(1,False),(2,False),(2,True)]:
        run=track(.3,6000,lambda t:3,1,.2,1,0,d,correct)
        print("delay, corrected, share range, mean excess loss",d,correct,min(run[-400:]),max(run[-400:]),
              mean((x-.6)**2 for x in run[-400:]))
    for h in (.25,.7,1):
        print("fraction of independently settled marginal-use scores",h,
              "end shares from .3 and .7",*(track(start,400,lambda t:1,h,.15,1,.6)[-1] for start in (.3,.7)))
    run=track(.3,12000,lambda t:2/(t+1)**.7,1,.2,1,0,4,False,1.0)
    print("bounded-noise diminishing gain, delay 4, last 500 mean share",mean(run[-500:]))
    # Transport between two scoring conventions with an exchange rate; check physical odds.
    for ratio in (.1,1,9,20):
        physical_odds = 1.5
        stored = (physical_odds/ratio)/(1+physical_odds/ratio)
        assert abs(stored/(1-stored)*ratio-physical_odds)<1e-12
        print("unit ratio, transported internal share, physical share",ratio,stored,physical_odds/(1+physical_odds))


if __name__=="__main__":
    main()
