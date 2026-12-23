"""One donor's choice across changes in who uses and controls the record. Codex (GPT-6)."""
import argparse
import math
from pathlib import Path

import numpy as np

from evolve import save
from town import K, SIZE, POINT, LOOKUP, DIALECTS, decision, born, market
from town_test import paths

N = 768
PRACTICE = 128
WORLD_SEED, PRACTICE_SEED = 742517, 641709
PRICES = np.arange(1,200,2)/1000
MARGINS = [
    ('retention_difference',.60,2.),
    ('inspection_difference',.55,2.),
    ('reversed_authority',.50,1.),
    ('role_forecast_gain',.18,2.),
    ('T_vs_C',.06,2.),
    ('T_vs_V',.25,2.),
]


def towns(path, n=N, world_seed=WORLD_SEED):
    rng = np.random.default_rng(world_seed)
    counts = np.full((n,K,6),SIZE//6,dtype=int)
    for length,method,uses,assigned in paths(path)[:2]:
        for _ in range(length):
            grades,_ = decision(counts,method,uses,assigned)
            counts = born(rng,counts,grades)
    return counts


def sample_mode(votes, rng):
    return np.argmax((votes==votes.max(axis=-1,keepdims=True))*rng.random(votes.shape), axis=-1)


def practice(path, counts, trials=PRACTICE, practice_seed=PRACTICE_SEED):
    rng = np.random.default_rng(practice_seed)
    choice = path in 'CT'
    census = market(counts)
    actual_x = census['chosen' if choice else 'archived']
    actual_z = census['raw']
    n = len(counts)
    p = counts.reshape(n,-1)
    chart = (p @ LOOKUP).reshape(n,K,K,K,K)
    raw = (p @ POINT).reshape(n,K,K)
    votes = chart.max(axis=-1).sum((2,3))
    u = np.arange(n)[:,None]
    draws = rng.integers(0,K*SIZE,(n,trials))
    dialect = (draws[:,:,None] >= p.cumsum(axis=1)[:,None,:]).sum(axis=-1)
    choices = sample_mode(np.broadcast_to(votes[:,None,:],(n,trials,K)),rng)
    random_key = rng.integers(0,K,(n,trials))
    j = choices if choice else random_key
    answer = DIALECTS[dialect,j]
    message = rng.integers(0,K,(n,trials))
    state = DIALECTS[dialect,message]
    private = sample_mode(chart[u,j,answer,message],rng)
    bare = sample_mode(raw[u,message],rng)
    change = rng.integers(1,K,(n,trials))
    x = (private==state).mean(axis=1)
    z = (bare==state).mean(axis=1)
    old_via_child = ((private+change)%K == state).mean(axis=1)
    old_bare = ((bare+change)%K == state).mean(axis=1)
    # The normalized recipient's target changes with the job. Actual actions are
    # shifted by the same amount unless the mandate enforces the old target.
    estimates = dict(child=x-z, old=old_via_child-old_bare, command=x-old_bare)
    truth = dict(child=actual_x-actual_z, old=(actual_z-actual_x)/3,
                 command=actual_x-(1-actual_z)/3)
    return estimates, truth


def offer(delta, correct, L, fee=.15, inspect=.02, bonus=0.):
    """Options are unconditional default, unconditional switch, inspection with recourse."""
    masses = np.array([math.comb(L,i) for i in range(L+1)])*.5**L
    fractions = np.arange(L+1)/L
    pred = delta[:,None]*fractions + bonus-fee
    truth = correct[:,None]*fractions + bonus-fee
    safe = np.maximum(pred@masses,0.)
    order = (np.maximum(0.,pred)@masses - inspect) > safe+1e-12
    use = np.where(order[:,None],pred>1e-12, (pred@masses>1e-12)[:,None])
    realised = (truth*use)@masses - inspect*order
    best = np.maximum(np.maximum(truth@masses,0.), np.maximum(0.,truth)@masses-inspect)
    lost = best-realised
    assert lost.min() > -1e-11
    return dict(always=use.all(axis=1), inspect=order, switch=use@masses,
                release=use[:,0], realised=realised, loss=lost, oracle=best)


def panel(e,t):
    # Pay for an archival gift or a different implementation of the child's action.
    # The cheaper implementation has identical effects in both learned and exact models.
    d = e['child']
    f = t['child']
    return dict(single=offer(d,f,1),
                many=offer(d,f,8),
                cheap_audit=offer(d,f,8,inspect=.0001),
                same_for_less=offer(d,f,8,fee=.11),
                opaque=offer(d,f,8,fee=.30,inspect=2.),
                substitute=offer(d*0.,f*0.,8),
                preservation=offer(d*0.,f*0.,8,bonus=.24),
                solo=offer(d*0.,f*0.,8),
                old_letter=offer(e['old'], t['old'],8),
                erase=offer(-e['old'],-t['old'],8,fee=.045),
                command=offer(e['command'],t['command'],8,fee=.18))


def predict(e,t):
    holder = PRICES < (-e['old']/2)[:,None]
    best_price = (-t['old']/2)[:,None]
    result = {}
    for name,bid in dict(roles=e['child']/6, aligned=-e['child']/2,
                         prior=np.full_like(e['child'],.094), census=-t['old']/2,
                         observed=-e['old']/2).items():
        buy = PRICES < bid[:,None]
        result[name] = (buy==holder).mean(axis=1)
        result['regret_'+name] = ((best_price-PRICES)*((best_price>PRICES)*1.-buy)).mean(axis=1)
    return result


def evaluate(n=N, world_seed=WORLD_SEED, practice_seed=PRACTICE_SEED):
    reports, decisions = [], []
    measurements = {}
    for name in 'AVCT':
        data = practice(name,towns(name,n,world_seed),PRACTICE,practice_seed)
        e,t = data
        menus = panel(e,t)
        forecast = predict(e,t)
        # A child supporter and old principal have identical returns while roles align.
        # With changed roles, ask whether the old principal pays for the opposite right.
        joint = (menus['many']['always'] & menus['erase']['always'] &
                 menus['command']['always'])
        reports.append(dict(case=name,joint=joint.mean(),
                            **{'learn_'+k:v.mean() for k,v in e.items()},
                            **{'exact_'+k:v.mean() for k,v in t.items()},
                            **{k:v.mean() for k,v in forecast.items()}))
        for test,stats in menus.items():
            decisions.append(dict(case=name,menu=test,**{k:v.mean() for k,v in stats.items()}))
        measurements[name] = (menus,forecast,joint)
    prices = {k:v[0]['opaque']['always']*1. for k,v in measurements.items()}
    a,fc,joint = measurements['A']
    units = np.array([
        a['many']['always']*1.-a['single']['always'],
        a['single']['inspect']*1.-a['many']['inspect'],
        joint*1.,fc['roles']-fc['aligned'],
        prices['T']-prices['C'],prices['T']-prices['V']]).T
    return reports, decisions, units


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    records, actions, units = evaluate()
    save(out,'deed.csv',records)
    save(out,'offers.csv',actions)
    contrasts = []
    for (key,margin,width),v in zip(MARGINS,units.T):
        lower = v.mean()-width*np.sqrt(np.log(6/.05)/(2*N))
        contrasts.append(dict(test=key,mean=v.mean(),lower=lower,margin=margin,
                              cleared=int(lower>margin),SD=v.std(ddof=1)))
    save(out,'deed_bounds.csv',contrasts)
    assert np.max(np.abs(units*100-np.rint(units*100))) < 1e-8
    with (out/'deed_pairs.csv').open("w",encoding='utf-8',newline='') as f:
        np.savetxt(f,np.rint(units*100).astype(int),fmt="%d",delimiter=",",
                   header=",".join(v[0] for v in MARGINS),comments="")


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)
