"""Reconstruct awards and the founder ledger with simulated individual projects.

Independent path through task outcomes. No optimization or filtering by
success. The sponsor's forecast equals the expectation of project credits.
"""
from pathlib import Path
import sys
import numpy as np
from measure import table
from grants import WORLDS, SPEC, score


def play(w, form, world, rng, p, home):
    kind, R, b = world
    # Double-check the earlier self's price by quadrature on the two
    # underlying draws. Distribution of the maximum on a midpoint grid.
    x = (np.arange(4096)+.5)/4096.
    free = w[0] > x
    mass = 2*x/len(x)
    cost = (mass*x*free).sum()
    recipient = (mass*free).sum()
    v = w[3] if p==1 and form in ('degrees','both') else w[1]
    internal = w[2] if form in ('both','personal') else 0.
    # Pulse the contract. At total control the true gains are additive.
    # With no control only the free-response test remains.
    offer = p*(v*recipient-cost)+internal*recipient
    n = 4096
    c = rng.uniform(-b,.4,n)
    keep = offer>c
    a,bx = rng.random((2,n,3))
    stakes = np.maximum(a,bx)
    act = keep[:,None] & (rng.random((n,3)) < p)
    choice = np.where(act & (w[0] > stakes), 1-home, home)
    given = choice!=home
    loss = (stakes*given).mean(axis=1)
    base = given[:,0]
    joint = (given.any(axis=1) if kind=='any' else
             given.all(axis=1) if kind=='all' else base)
    met = np.where(rng.random(n)<.70, base, joint)
    # Baseline accepts only paid roles and always keeps the resource.
    realized = R*met-loss-keep*c+np.minimum(0,c)
    return np.array([keep.mean(),given.mean(),met.mean(),loss.mean(),
                     realized.mean(),offer])


def main(work):
    rows = []
    for i, world in enumerate(WORLDS):
        for j,form in enumerate(SPEC):
            rng = np.random.default_rng([855393,i,j])
            W = np.load(work/f'grant_{i}_{form}.npz')['history'][-1]
            results = np.array([[play(w,form,world,rng,p,h%2) for p in [.45,1.]]
                                for h,w in enumerate(W)])
            listed = score(W,world,form,True)
            bid = np.stack([listed['low_offer'],listed['high_offer']],axis=1)
            worst = abs(results[:,:,5]-bid).max()
            assert worst<.001
            for k,target in enumerate(('accept','donations','delivered','expense','profit')):
                r = results[:,:,k].mean(axis=1)
                gap = r-listed[target]
                se = gap.std(ddof=1)/np.sqrt(len(gap))
                rows.append(dict(index=i,form=form,target=target,
                            expected=listed[target].mean(),sample=r.mean(),
                            difference=gap.mean(),se=se,max_bid_error=worst))
                assert abs(gap.mean()) < 6*se + .0005
    table(work,'grant_replay',rows)
    print(max(abs(z['difference']) for z in rows),max(z['max_bid_error'] for z in rows))


if __name__=='__main__':
    main(Path(sys.argv[1]))
