"""Coherent randomized payout laws and the amount of physical support they must retain."""

import argparse
import json
from math import ceil,log2
from pathlib import Path

import numpy as np
import tariff_sketch as sketch


def strata(x,p,n):
    # Equal-mixture quantiles. At the location of a physical atom the CDF jumps.
    cum=np.r_[0.,np.cumsum(p)]
    r=(x+cum[1:])/2
    cuts=[0.,1.]
    for level in np.arange(1,n)/n:
        i=np.searchsorted(r,level)
        if i==len(x) or 2*level<=x[i]+cum[i]:
            cuts.append(2*level-cum[i])
        else:
            cuts.append(x[i])
    cuts=np.unique(np.clip(cuts,0,1))
    regions=[]
    for l,u in zip(cuts,cuts[1:]):
        ix=np.where((x>l)&(x<u))[0]
        mass=p[ix].sum()
        assert u-l+mass<=2/n+1e-10
        if mass:
            regions.append((ix,p[ix]/mass,mass))
    for point in cuts:
        i=np.where(x==point)[0]
        if len(i):
            regions.append((i,np.ones(1),p[i[0]]))
    assert abs(sum(a[-1] for a in regions)-1)<1e-10
    return regions


def build(x,p,n,rng):
    regions=strata(x,p,n)
    pos=[rng.choice(ix,p=prob) for ix,prob,_ in regions]
    grid=ceil(n**1.5)
    order=np.argsort(pos)
    locations=np.rint(grid*x[pos]).astype(int)[order]
    masses=np.array([m for _,_,m in regions])[order]
    cumulative=np.rint(np.cumsum(masses)*grid).astype(int)
    # At most 2n+1 sorted records plus an explicit count, with a fixed simple encoding.
    block=grid.bit_length()
    count=(2*n+1).bit_length()
    word=f"{len(pos):0{count}b}"+"".join(f"{i:0{block}b}{j:0{block}b}" for i,j in zip(locations,cumulative))
    size=int(word[:count],2)
    pairs=np.array([[int(word[count+(2*i+j)*block:count+(2*i+j+1)*block],2) for j in (0,1)]
                    for i in range(size)])
    weights=np.diff(np.r_[0,pairs[:,1]])/grid
    assert min(weights)>=0 and abs(sum(weights)-1)<1e-10
    return pairs[:,0]/grid,weights,len(word),count+(2*n+1)*2*block


def location_checks():
    # Verify the two ingredients of the location lower bound against actual signed measures.
    rng=np.random.default_rng(53172)
    m=7
    grid=np.arange(32*m+1)/(32*m)
    signs=1-2*((np.arange(2**m)[:,None]>>np.arange(m))&1)
    cells=(np.arange(m)[:,None]/m<=grid)&(grid<=(np.arange(m)[:,None]+1)/m)
    u=m*grid[None,:]-np.arange(m)[:,None]
    plateau=np.maximum(0,np.minimum(1,np.minimum(4*u,4*(1-u))))*cells
    choices=np.array([10,16,22])
    positions=32*np.arange(m)[:,None]+choices
    rho=1/(32*m)
    rows=[]
    for mix in (0.,.25,.75):
        errors=[]
        for _ in range(96):
            code=rng.integers(3,size=m)
            ref=positions[np.arange(m),code]
            positive=np.bincount(ref,weights=np.full(m,1/m),minlength=len(grid))
            other=np.bincount(rng.integers(len(grid),size=19),minlength=len(grid))/19
            negative=np.bincount(rng.integers(len(grid),size=7),minlength=len(grid))/7
            law=(1-mix)*positive+2*mix*other-mix*negative
            pos=np.maximum(law,0)
            neg=-np.minimum(law,0).sum()
            local=plateau@law
            discrepancy=np.linalg.norm(local-1/m)
            money=np.abs(signs@(local-1/m)).mean()/(4*m)
            assert discrepancy<=4*np.sqrt(3)*m*money+1e-12
            dist=np.min(abs(grid[:,None]-grid[ref]),axis=1)
            disjoint=abs(grid[None,None,:]-grid[positions][:,:,None])<rho/2
            guess=(disjoint@pos).argmax(1)
            charge=float(np.minimum(dist,rho/2)@law)
            outside=pos[dist>=rho/2].sum()
            assert outside<=abs(charge)/(rho/2)+neg+1e-10
            wrong=np.mean(guess!=code)
            assert wrong<=2*np.sqrt(m)*discrepancy+4*outside+1e-10
            errors.append((wrong,money,abs(charge),neg))
        rows.append(dict(mix=mix,mean=np.mean(errors,axis=0).tolist()))
    return rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("positive_archive.json"))
    args=ap.parse_args()
    data=np.load(args.cache/"cart_paths.npz")
    x,counts=np.unique(1-.99**data["length"][1536:],return_counts=True)
    p=counts/counts.sum()
    truth=sketch.tariffs(x)@p
    rng=np.random.default_rng(89402)
    out=[]
    for n in (4,16,64):
        errors=[]
        h=[]
        lengths=[]
        for _ in range(192):
            points,weights,bits,worst=build(x,p,n,rng)
            errors.append(sketch.tariffs(points)@weights-truth)
            h.append(sketch.simultaneous(x,p,points,weights))
            lengths.append(bits)
        out.append(dict(n=n,actual_bits=int(max(lengths)),fixed_budget_bits=worst,
                        fixed_worst_sample_rms=float(np.mean(np.array(errors)**2,axis=0).max()**.5),
                        theoretical_rms_bound=1.5*n**-1.5,
                        mean_simultaneous=float(np.mean(h))))
    args.output.write_text(json.dumps(dict(cart=out,location_tests=location_checks()),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
