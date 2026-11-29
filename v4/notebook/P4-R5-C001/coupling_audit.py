"""Audit dependence with preselected events and exactly price the parity-lattice limit."""

import argparse
import itertools
from functools import cache
import json
from pathlib import Path

import numpy as np
from power_options import contexts, paired_blocks
from power_source import observed
from scipy.spatial.distance import cdist


def distributions(sample):
    hist = np.zeros((13,13,13))
    np.add.at(hist,tuple(sample.T),1/len(sample))
    genuine = hist.cumsum(0).cumsum(1).cumsum(2)[:12,:12,:12]
    cdfs = [hist.sum(axis=tuple(j for j in range(3) if j!=i)).cumsum()[:12] for i in range(3)]
    product = np.einsum("i,j,k->ijk",*cdfs)
    return 1-genuine.ravel(),1-product.ravel()


def forecasts(train,prices,test,actual,seed):
    ids = np.argsort(cdist(test,train),axis=1)[:,:32]
    grid = np.array(list(itertools.product(range(12),repeat=3)))
    rows = {m:[] for m in ("diagnostic","uncertain","previous_price","uniform")}
    rng = np.random.default_rng(seed)
    for neighbors,ctx,state in zip(ids,test,actual):
        p,q = distributions(prices[neighbors])
        level = int(np.clip(np.rint(np.mean(6*(ctx[:3]+1))),0,11))
        chosen = dict(diagnostic=int(np.argmax(abs(p-q))),uncertain=int(np.argmin(abs((p+q)/2-.5))),
                      previous_price=level*(12*12+12+1),uniform=int(rng.integers(len(grid))))
        for name,i in chosen.items():
            rows[name].append((p[i],q[i],int(any(state>grid[i])),*grid[i]))
    return {m:np.array(v) for m,v in rows.items()}


def parity(m,d):
    grid = np.indices((m,)*d).sum(axis=0)
    diff = (2/m**d)*(-1.)**grid
    assert np.isclose(abs(diff).sum()/2,1)
    for axis in range(d):
        assert np.max(abs(diff.sum(axis=axis))) < 1e-14
    orthant = diff.copy()
    for axis in range(d):
        orthant = orthant.cumsum(axis=axis)
    gap = np.max(abs(orthant))
    assert np.isclose(gap,2/m**d)
    # Repricing a unit increase recovers the orthant. The level is the sum of
    # those differences over future common strike increases (in tick units).
    shifted = orthant.copy()
    level_gap = orthant.copy()
    for _ in range(m-1):
        opt = (slice(0,-1),)*d
        nxt = (slice(1,None),)*d
        tmp = np.zeros_like(shifted)
        tmp[opt] = shifted[nxt]
        shifted = tmp
        level_gap += shifted
    assert np.isclose(abs(level_gap).max(), 1/m**(d-1))
    n80 = int(np.ceil(np.log(.4)/np.log1p(-gap)))
    assert 1-(1-gap)**n80/2 >= .8 and 1-(1-gap)**(n80-1)/2 < .8
    return dict(levels=m,dimensions=d,best_single_audit=float(gap),
                checks_for_80_percent=n80,max_cash_gap_ticks=float(abs(level_gap).max()),full_read_accuracy=1.)


def retained(m, d, max_queries):
    coordinates = list(itertools.product(range(m),repeat=d))
    plus = sum(1<<i for i,x in enumerate(coordinates) if sum(x)%2==0)
    all_states = (1<<len(coordinates))-1
    questions = [sum(1<<i for i,x in enumerate(coordinates) if all(a<=b for a,b in zip(x,k)))
                 for k in coordinates]
    @cache
    def optimal(states, budget):
        size = states.bit_count()
        minority = min((states&plus).bit_count(), (states&~plus).bit_count())
        if not budget or not minority:
            return size-minority
        best = size-minority
        for question in questions:
            a = states&question
            if a and a != states:
                best = max(best,optimal(a,budget-1)+optimal(states^a,budget-1))
                if best == size:
                    break
        return best
    return dict(levels=m,dimensions=d,within_record=[optimal(all_states,k)/len(coordinates)
                                                      for k in range(max_queries+1)])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("coupling_audit.json"))
    args=ap.parse_args()
    days,tick,_ = observed(args.cache)
    train,prices,test,true = contexts(days,tick)
    dates = [d for i,d in enumerate(days) if i and (d-days[i-1]).days==1 and d.year<2024]
    early = np.array([d.year<2023 for d in dates])
    cal = forecasts(train[early],prices[early],train[~early],prices[~early],98331)
    field = forecasts(train,prices,test,true,63491)
    result = []
    rng = np.random.default_rng(72917)
    for m,table in field.items():
        p,q,y = table[:,:3].T
        a,b,c = cal[m][:,:3].T
        shrink = float(np.clip(np.dot(a-b,c-b)/np.dot(a-b,a-b),0,1))
        f = shrink*p+(1-shrink)*q
        errs = {"joint":(p-y)**2,"independent":(q-y)**2,"shrink":(f-y)**2}
        result.append(dict(method=m,distinct_menus=len(np.unique(table[:,3:],axis=0)),
                           mean_forecast_gap=float(abs(p-q).mean()),
                           registry_guess_accuracy=float((1+abs(p-q).mean())/2),
                           test_event_rate=float(y.mean()),shrink_fitted_2023=shrink,
                           brier={k:float(v.mean()) for k,v in errs.items()},
                           joint_minus_independent=paired_blocks(errs["joint"],errs["independent"],rng),
                           shrink_minus_independent=paired_blocks(errs["shrink"],errs["independent"],rng)))
    out=dict(days_2023=int(sum(~early)),days_2024=len(test),selected=result,
             retained=[retained(2,3,3),retained(4,2,4),retained(4,3,3),retained(8,2,3)],
             checkerboards=[parity(m,d) for m in (2,4,8,12) for d in (2,3,4)])
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
