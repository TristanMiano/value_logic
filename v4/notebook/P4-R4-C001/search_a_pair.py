"""Stress-test the least favorable product prior against conditional filing."""
from functools import cache

import numpy as np

from select_a_pair import H, SIGNS, check


def candidates(rng,horizon,count):
    x,j = rng.uniform(.005,.97,size=(2,count))
    rates = rng.uniform(.51,.98,size=(2,count))
    fee = rng.uniform(.0001,.115,size=count)
    far = rng.uniform(.6,1.,size=(2,count))
    high_x = x+(1-x)*far[0]
    high_j = j+(1-j)*far[1]
    def joint(a,b):
        return (1+a[:,None]*SIGNS[:,0])*(1+b[:,None]*SIGNS[:,1])/4
    prior = joint(x,j)
    plus = [(1+(2*s[:,None]-1)*SIGNS[:,i])/2 for i,s in enumerate(rates)]
    @cache
    def plan(xp,xm,jp,jm):
        counts = (xp,xm,jp,jm)
        likelihood = plus[0]**xp*(1-plus[0])**xm * plus[1]**jp*(1-plus[1])**jm
        weight = prior*likelihood
        opts = [np.broadcast_to((H<0).astype(float),weight.shape),
                np.broadcast_to((H>0).astype(float),weight.shape)]
        if sum(counts) < horizon:
            for i,p in enumerate(plus):
                a,b = list(counts),list(counts)
                a[2*i]+=1
                b[2*i+1]+=1
                opts.append(p*plan(*a)+(1-p)*plan(*b)-fee[:,None])
        array = np.stack(opts)
        choice = (array*weight).sum(axis=2).argmax(axis=0)
        return array[choice,np.arange(count)]
    policy = plan(0,0,0,0)
    base = (policy*prior).sum(axis=1)
    boundary = np.min([np.sum(policy*joint(a,b),axis=1) for a in (x,high_x) for b in (j,high_j)],axis=0)
    losses = base-boundary
    index = losses.argmax()
    plan.cache_clear()
    return (losses[index],(x[index],high_x[index]),(j[index],high_j[index]),
            tuple(rates[:,index]),fee[index],horizon), np.sum(losses>1e-8)


if __name__ == "__main__":
    rng = np.random.default_rng(497355)
    found = 0
    best = (0,None)
    for n in (3,4,5,6,7,8):
        for _ in range(4):
            item,bad = candidates(rng,n,512)
            found+=bad
            if item[0]>best[0]:
                best=item
    print("menus, below-base prescriptions",6*4*512,found,"largest at",best)
    if best[0]>1e-8:
        delta,x,j,rates,fee,n = best
        print("exact-policy optimization and least favorable mixture",check(x,j,n,rates,fee))
