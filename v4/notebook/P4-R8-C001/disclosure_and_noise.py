"""Disclosure optimality and a bounded hitting-probability computation off the one-sensor grid."""

from math import atanh, exp, log, tanh

import numpy as np
from scipy.optimize import brentq

from one_more_judge import STEP, benefit, option, private, returns


def frontier():
    for followers in (1,2,3):
        band=brentq(lambda z: benefit(z,followers),0.,.6)
        upper=1/(1+exp(2*atanh(band)-STEP))
        full=returns(followers,.8,horizon=400)
        # Approach the open edge on its fully active side; avoid the numerical tie convention.
        safe=returns(followers,upper-1e-8,horizon=400)
        crossing=np.flatnonzero(safe.cumsum()>full.cumsum()+1e-10)[0]+1
        def difference(d):
            return (d**np.arange(len(full))) @ (full-safe)
        dc=brentq(difference,0,.995)
        print('followers, strongest fully operating accuracy supremum, crossover horizon,'
              ' discount crossing, first/50th cumulative return at supremum',
              followers,round(upper,7),crossing,round(dc,7),round(safe[0],6),round(safe[:50].sum(),6))


def band_for_noisy_archive(share, followers):
    def gain(z):
        after=.5*option(z)
        for prob,r in ((1-share,.6),(share,.5)):
            for s in (-1,1):
                after += .25*prob*(1+s*r*z)*option((z+s*r)/(1+s*r*z))
        return private(z)+followers*(after-option(z))
    return 2*atanh(brentq(gain,0,.6)) if gain(0)<0 else -1.


def recover_if_true_plus(start,band,share,steps=100,upper=15):
    """Track signed readings only. Remaining mass plus likelihood overshoot bounds the error."""
    if abs(start)<=band:
        return 0.,0.
    side=2*steps+3
    ix=np.arange(side)-side//2
    odds=start+ix[:,None]*STEP+ix[None,:]*log(3)
    trap=np.abs(odds)<=band+1e-13
    escaped=odds>=upper
    mass=np.zeros((side,side))
    mass[side//2,side//2]=1.
    parked=0.
    for _ in range(steps):
        moving=np.zeros_like(mass)
        moving[1:]+=mass[:-1]*(1-share)*.8
        moving[:-1]+=mass[1:]*(1-share)*.2
        moving[:,1:]+=mass[:,:-1]*share*.75
        moving[:,:-1]+=mass[:,1:]*share*.25
        parked+=moving[escaped].sum()
        moving[escaped | trap]=0
        mass=moving
    # Under S=+, exp(-log odds) is a positive likelihood-ratio martingale while active.
    return parked*(1-exp(band-upper)), min(1.,parked+mass.sum())


def noisy_test():
    for share in (0.,.01,.1,.5,1.):
        band=band_for_noisy_archive(share,2)
        results=[]
        for accuracy in (.8,2/3):
            start=log(accuracy/(1-accuracy))
            plus=np.array(recover_if_true_plus(start,band,share))
            minus=np.array(recover_if_true_plus(-start,band,share))
            bounds=accuracy*plus+(1-accuracy)*minus
            results.append(bounds)
        print('share of .75 archive reports', share,'inactive |z|',round(tanh(band/2),6),
              'strong / weaker bounds',*(v.round(7) for v in results))
        if share==0:
            assert results[0][0]<=.6<=results[0][1]+1e-12
            assert results[1][0]>.99999


if __name__=='__main__':
    frontier()
    noisy_test()
