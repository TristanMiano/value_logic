"""Measure actual acts and costs next to the distribution of the rights to decide."""
from pathlib import Path
import sys
import numpy as np
from succession import (stationary, transition, group, path, loss, KEYS, MU,
                        SLOTS, summarize)
from school import save


def choices(x,y,ix,iy,r,alpha,fee=.02):
    k = loss(x,y)
    fit,baseline = loss(r,x),loss(r,y)
    spend = fee*k
    rows = []
    for own,order in ((x,ix),(y,iy)):
        estimate = own+alpha*(r-own)
        retain = loss(estimate,own)
        terms = []
        for base in (x,y):
            leave = loss(estimate,base)
            use = loss(estimate,order)+spend
            teach = np.clip((np.minimum(leave,use)-retain)/k,0,1)
            mandated = (use<leave)*(1-teach)
            unchanged = 1-teach-mandated
            charge = .5*k*teach**2+spend*mandated
            physical = (teach*loss(r,own)+mandated*loss(r,order)+unchanged*loss(r,base))
            terms.append(dict(teach=teach,instruct=mandated,fee=charge,task=physical,
                              net_loss=physical+charge))
        rows.append(terms)
    tx,ty = rows[0][1]["teach"],rows[1][0]["teach"]
    p = stationary(*transition(tx[:,None],ty[:,None]))
    q = np.arange(SLOTS+1)/SLOTS
    def score(weights):
        output = {}
        for col in rows[0][0]:
            c = np.array([[d[col] for d in row] for row in rows])
            val = ((q*q)*c[0,0,:,None]+(1-q)**2*c[1,1,:,None]+
                   (q*(1-q))*(c[0,1]+c[1,0])[:,None])
            selected = (1-MU)*(weights*val).sum(1)
            if col in ("task","net_loss"):
                selected += MU*.5*(fit+baseline)
            output[col] = selected
        return output
    return p,score


def cases(site,role,x,y,m,n,r):
    k = loss(x,y)
    baseline,fit = loss(r,y),loss(r,x)
    for level in (1,2,4,8):
        first = None
        prev = None
        for a in (0.,.10,.25,.5,.75,.90,1.):
            p,value = choices(x,y,m[:,level-1],n[:,level-1],r,a)
            q = np.arange(SLOTS+1)/SLOTS
            raw = value(p)
            own = raw["net_loss"]
            if first is None:
                first = p
                prev = value(first)["net_loss"]
            fixed = value(first)["net_loss"]
            assert np.all(fixed<=prev+1e-12)
            prev = fixed
            rights = p@q
            score = dict(share=rights,relative_full=baseline-fit,
                         relative_default=rights*(baseline-fit),
                         physical_gain=baseline-raw["task"],net_gain=baseline-own,
                         num_wins=(baseline>own).astype(float),
                         unchanged_mix=baseline-fixed,mix_shift=fixed-own,
                         scaled=(baseline-own)/k,**raw)
            yield dict(site=site,role=role,k=level,credit=a,**summarize(score))


def run(work,out):
    rows = []
    for site in KEYS:
        with np.load(path(work,site,16)) as f:
            panel = dict(f.items())
        for role in ("mid","quiet"):
            rows.extend(cases(site,role,*group(panel,role)))
    save(out/"succession_use.csv",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
