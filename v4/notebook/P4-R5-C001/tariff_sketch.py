"""Bit-costed archives for arbitrary one-Lipschitz tariffs on a bounded return."""

import argparse
import json
from math import ceil,comb,log2
from pathlib import Path

import numpy as np
from receipt_precision import rank_vector,unrank


def restrict(points,weights,n):
    where=points*n
    ix=np.minimum(np.floor(where).astype(int),n-1)
    t=where-ix
    spread=np.bincount(ix,weights*(1-t),minlength=n+1)+np.bincount(ix+1,weights*t,minlength=n+1)
    tents=np.bincount(ix,weights*2*np.minimum(t,1-t),minlength=n)
    return spread,tents


def setup(points,weights,n):
    depth=ceil(log2(n)/2)
    masses,_=restrict(points,weights,n)
    cum=np.clip(np.cumsum(masses[:-1]),0,1)*n
    floor=np.floor(cum).astype(int)
    increments=np.diff(np.r_[0,floor]).tolist()
    rank,bits=rank_vector(increments,n)
    levels=[]
    for s in range(depth):
        m=n<<s
        k=n>>s
        _,t=restrict(points,weights,m)
        prob=np.r_[t,max(0.,1-sum(t))]
        prob/=sum(prob)
        levels.append((m,k,prob))
        bits+=(comb(m+k,m)-1).bit_length()
    return dict(n=n,depth=depth,coarse=(rank,cum-floor,floor),levels=levels,bits=bits+n)


def sample(code,rng,roundtrip):
    n=code["n"]
    rank,frac,floor=code["coarse"]
    up=rng.random(n)<frac
    if roundtrip:
        received=np.cumsum(unrank(rank,n,n))+up
        assert np.array_equal(received,floor+up)
    coarse=(floor+up)/n
    count=n<<code["depth"]
    mass=np.zeros(count+1)
    mass[::count//n]=np.diff(np.r_[0.,coarse,1.])
    for m,k,prob in code["levels"]:
        drawn=rng.multinomial(k,prob)[:-1]
        if roundtrip:
            rank,bits=rank_vector(drawn.tolist(),k)
            assert np.array_equal(unrank(rank,m,k),drawn)
            assert bits==(comb(m+k,m)-1).bit_length()
        mult=count//m
        idx=np.arange(m)*mult
        mass[idx+mult//2]+=drawn/k
        mass[idx]-=drawn/(2*k)
        mass[idx+mult]-=drawn/(2*k)
    assert abs(sum(mass)-1)<1e-9
    return mass


def tariffs(points):
    g=[points,np.maximum(points-.43,0),np.maximum(0,.22-abs(points-.59)),
       .5+np.sin(6*points)/6]
    for cycles in (3,11,29):
        g.append(np.abs(np.mod(points,1/cycles)-.5/cycles))
    knots=np.linspace(0.,1.,65)
    rng=np.random.default_rng(8149)
    for _ in range(13):
        slopes=rng.choice([-1,1],len(knots)-1)
        vals=np.r_[0,np.cumsum(slopes)/64]
        g.append(np.interp(points,knots,vals))
    return np.array(g)


def simultaneous(points,weights,grid,mass):
    knots=np.unique(np.r_[0.,points,grid,1.])
    error=np.zeros(len(knots))
    np.add.at(error,np.searchsorted(knots,points),weights)
    np.add.at(error,np.searchsorted(knots,grid),-mass)
    return float(np.dot(np.abs(np.cumsum(error)[:-1]),np.diff(knots)))


def state_value(points,weights,n,rng):
    code=setup(points,weights,n)
    grid=np.linspace(0,1,(n<<code["depth"])+1)
    f=tariffs(grid)
    truth=tariffs(points)@weights
    # Spend the same budget on a sorted, equal-mass, nearest-grid quantile law.
    q=1
    while (comb(2*q+2,q+1)-1).bit_length()<=code["bits"]:
        q+=1
    cs=np.cumsum(weights)
    ix=np.minimum(np.searchsorted(cs,(np.arange(q)+.5)/q),len(points)-1)
    qx=np.round(q*points[ix])/q
    other=tariffs(qx).mean(1)-truth
    err=[]
    sup=[]
    neg=[]
    for i in range(320):
        mass=sample(code,rng,roundtrip=i<4)
        err.append(f@mass-truth)
        sup.append(simultaneous(points,weights,grid,mass))
        neg.append(-np.minimum(0,mass).sum())
    errors=np.array(err)
    return dict(n=n,bits=code["bits"],samples=320,query_count=len(f),grid=len(grid),
                fixed_worst_sample_rms=float(np.mean(errors**2,axis=0).max()**.5),
                fixed_theoretical_rms_bound=n**-1.5,simultaneous_mean=float(np.mean(sup)),
                mean_negative_mass=float(np.mean(neg)),equal_budget_quantile_atoms=q,
                quantile_fixed_largest=float(max(abs(other))),quantile_simultaneous=simultaneous(
                    points,weights,qx,np.ones(q)/q))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("tariff_sketch.json"))
    args=ap.parse_args()
    data=np.load(args.cache/"cart_paths.npz")
    rng=np.random.default_rng(190157)
    durations=data["length"][1536:]
    empirical=1.-.99**durations
    points,counts=np.unique(empirical,return_counts=True)
    synthetic=np.sort(rng.uniform(0,1,1021))
    scores=rng.uniform(.1,2,len(synthetic))
    cases={"frozen_cartpole":(points,counts/counts.sum()),"unstructured":(synthetic,scores/scores.sum())}
    rows={key:[state_value(xs,ws,n,rng) for n in (4,16,64)] for key,(xs,ws) in cases.items()}
    args.output.write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
