"""Learn how much a lesson is doing from consequential authority offers. Codex (GPT-6)."""
import argparse
from pathlib import Path

import numpy as np

from deed import towns, sample_mode
from evolve import save
from town import DIALECTS, SIZE, K, market, POINT, LOOKUP

MARKETS = 768
CASES = 384
DEPTH = 11
AIM = [
    ("balanced_three_minus_two", .55, 2.),
    ("unequal_two", .72, 1.),
    ("balanced_three", .72, 1.),
    ("balanced_three_minus_base", .15, 2.),
    ("unequal_ticket_minus_nominal", .15, 2.),
    ("unequal_ticket", .90, 1.),
]


def education(counts, rng, size=CASES):
    """One matched practical history within each town, roles O, C, U in that order."""
    n = len(counts)
    p = counts.reshape(n,-1)
    chart = (p @ LOOKUP).reshape(n,K,K,K,K)
    raw = (p @ POINT).reshape(n,K,K)
    u = np.arange(n)[:,None]
    draws = rng.integers(0,K*SIZE,(n,size))
    house = (draws[:,:,None] >= p.cumsum(axis=1)[:,None,:]).sum(axis=-1)
    question = rng.integers(0,K,(n,size))
    reply = DIALECTS[house,question]
    m = rng.integers(0,K,(n,size))
    state = DIALECTS[house,m]
    lesson = sample_mode(chart[u,question,reply,m],rng)
    bare = sample_mode(raw[u,m],rng)
    child = rng.integers(1,K,(n,size))
    other = (child-1+rng.integers(1,K-1,(n,size)))%(K-1)+1
    assert ((child!=other) & (other!=0)).all()
    offsets = np.stack((child*0,child,other),axis=2)
    act = (np.stack((lesson,bare),axis=2)[:,:,:,None]+offsets[:,:,None,:]) % K
    old_rate = (act==state[:,:,None,None]).mean(axis=1)
    new_rate = (act==((state+child)%K)[:,:,None,None]).mean(axis=1)
    return old_rate,new_rate


def elicit(value):
    """Infer a willingness to switch from binary paid decisions only."""
    left = np.full_like(value,-2.)
    right = np.full_like(value,2.)
    for _ in range(DEPTH):
        offer = (left+right)/2
        buy = value>offer
        left = np.where(buy,offer,left)
        right = np.where(buy,right,offer)
    return (left+right)/2


def observe(receipts, premium, need):
    # Dimensions are world, intervention (full or limited), record, mandate.
    service = np.stack([np.ones_like(need),need],axis=1)[:,:,None,None]
    values = premium[:,None,:,:]+service*receipts[:,None,:,:]
    prices = elicit(values[:,:,:,[0,0,1]] - values[:,:,:,[1,2,2]])
    transfer = elicit(values[:,:,0,1]-values[:,:,1,1])
    return prices,transfer,elicit(need)


def forecast(prices, transfer, ticket):
    def fraction(diff):
        x,z = diff[:,0,:],diff[:,1,:]
        denominator = (x*x).sum(axis=1)
        ratio = np.divide((x*z).sum(axis=1),denominator,
                          out=np.full(len(x),np.inf),where=denominator>0)
        return 1-ratio
    changes = prices[:,0]-prices[:,1]
    two = fraction(changes[:,:,:1])
    three = fraction(changes[:,:,1:])
    nominal = 2*transfer[:,1]-transfer[:,0]
    calibrated = (transfer[:,1]-ticket*transfer[:,0])/(1-ticket)
    return dict(two=two, three=three, nominal=nominal, ticket=calibrated)


def judge(q, direct, result):
    data = {}
    for key,pred in list(result.items())+[('constant',np.full_like(q,.864))]:
        if key in ('nominal','ticket'):
            data[key] = (pred>.05)==(direct>.05)
            data[key+'_mae'] = np.abs(pred-direct)
        else:
            data[key] = abs(pred-q)<.10
            data[key+'_miss'] = ~np.isfinite(pred)
            data[key+'_bounded_mae'] = np.where(np.isfinite(pred),
                                                 abs(np.clip(pred,0.,1.)-q),1.)
    return data


def study():
    counts = towns('A',MARKETS,321643)
    census = market(counts)
    q = 1-(census['raw']-.25)/(census['archived']-.25)
    rng = np.random.default_rng(983974)
    old,new = education(counts,rng)
    premium = rng.uniform(-.15,.15,(MARKETS,2,3))
    actual = premium[:,0,1]-premium[:,1,1]
    prior = rng.choice([.2,.8],size=MARKETS)
    need = (1+rng.binomial(64,prior))/66
    multiplier = rng.uniform(.75,1.25,MARKETS)
    rows,series = [],[]
    for a in (.5,.15):
        learned = multiplier[:,None,None]*(a*old+(1-a)*new)
        result = forecast(*observe(learned,premium,need))
        report = judge(q,actual,result)
        rows.append(dict(old_share=a, true_fraction=q.mean(), gift=(actual>.05).mean(),
                         **{k:v.mean() for k,v in report.items()}))
        series.append(report)
    b,u=series
    units = np.stack((b['three']*1.-b['two'],u['two'],b['three'],
                      b['three']*1.-b['constant'],u['ticket']*1.-u['nominal'],u['ticket']),axis=1)
    return rows,units


def main(folder):
    folder.mkdir(parents=True,exist_ok=True)
    rows,units = study()
    save(folder,'mark.csv',rows)
    bounds = []
    for (test,margin,width),col in zip(AIM,units.T):
        lower = col.mean()-width*np.sqrt(np.log(len(AIM)/.05)/(2*MARKETS))
        bounds.append(dict(test=test,mean=col.mean(),lower=lower,margin=margin,
                           cleared=int(lower>margin),SD=col.std(ddof=1)))
    save(folder,'mark_bounds.csv',bounds)
    with (folder/'mark_pairs.csv').open('w',encoding='utf8',newline='') as f:
        np.savetxt(f,units.astype(int),fmt='%d',delimiter=',',comments='',
                   header=','.join(v[0] for v in AIM))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)
