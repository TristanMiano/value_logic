"""Reintegrate market prices and verify matching using exact fractions. Codex (GPT-6)."""
from fractions import Fraction as Q

import numpy as np
import ask as a


def schedules(g,p,x,q):
    b,lo,hi = g[:3]
    z = np.clip(np.linspace(lo,hi,len(p)),0,1)
    total = 0.
    for mass,w,top,c in zip([.6,.2,.2],g[3:],[.5,.125,.125],[None,0.,.55]):
        parts = [(q,True,0.), (q,False,0.), ((1-2*q)*w/top,True,.5*w),
                 ((1-2*q)*(top-w)/top,False,0.)]
        for chance,check,h in parts:
            t = z if check else np.full_like(z,b)
            if c is None:
                value = p@(t*(x-.5*t))
            else:
                value = p@((t>c)*(x-c))
            total += mass*chance*(value-h)
    return total


def exact():
    for p,lo,hi in [(Q(155,261),Q(1,4),Q(104,155)),(Q(30,31),Q(-1),Q(11,20))]:
        assert p*hi+(1-p)*lo==Q(1,2)
        assert p*hi**2+(1-p)*max(lo,0)**2==Q(363,1240)
        print('Bids:',(Q(363,1240)-Q(1,4))/2,(1-p)*max(-lo,0),p*max(hi-Q(11,20),0))


def main():
    exact()
    rng = np.random.default_rng(994738)
    tested = 0
    for p,x,q in zip(*a.habitats()):
        w = np.clip(a.oracle(p,x),0,a.HIGH[3:])
        g0 = np.r_[.5,x[0],x[-1],w]
        optimal = schedules(g0,p,x,q)
        for g in [g0,a.LOW,a.HIGH,*rng.uniform(a.LOW,a.HIGH,(256,6))]:
            s = a.earnings(g,p,x,q)
            assert abs(schedules(g,p,x,q)-s)<1e-12
            assert s<optimal+1e-12
            tested += 1
    print(tested,'schedules agree with integrated prices.')


if __name__=='__main__':
    main()
