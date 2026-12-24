"""Check option, observational equality and investigation prices in C013.
Codex (GPT-6). Costs in units of a single correct job. Run python -B rights.py.
"""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import log, sqrt
from scipy.special import expit
from scipy.stats import binom
import numpy as np
from option import RHO, GAP, FEE, RENT, distribution


def small():
    """Enumerate complete small panels with exact rational probabilities."""
    rho = Q(3,4)
    def prob(items, state):
        p = Q(1)
        for z in items:
            p *= rho if z==state else 1-rho
        return p
    for n,m in [(1,2),(3,4),(4,6)]:
        seen = {1: Counter(), -1: Counter()}
        gains = Counter()
        tie = Q()
        for vote in product((1,-1),repeat=m):
            for state in (1,-1):
                p = prob(vote,state)/2
                if sum(vote)==0:
                    tie += p
                for typ in (1,-1):
                    advice = typ*state if not sum(vote) else (1 if sum(vote)>0 else -1)
                    seen[typ][vote,advice] += p
                    for jobs in product((1,-1),repeat=n):
                        # Reference action at a tie is always +1.
                        baseline = 1 if sum(vote)>=0 else -1
                        delta = jobs.count(advice)-jobs.count(baseline)
                        gains[typ] += p*prob(jobs,state)*delta
        assert seen[1]==seen[-1] and sum(seen[1].values())==1
        assert gains[1]==-gains[-1]==n*(rho-Q(1,2))*tie
        print('finite n m',n,m,'tie',tie,'gross gains',gains[1],gains[-1])


def survives(n, c, h=0.):
    """Remove jobs, without changing the public panel, unit stakes or fees."""
    _, mass, error = distribution(n,c)
    def value(k):
        net = k*GAP*(error-h)-FEE
        v = mass@np.maximum(0.,net)
        assert mass[0]*max(0., k*GAP*(.5-h)-FEE) <= v+1e-11
        assert v <= mass[0]*k/2+1e-11
        return v, mass@(net>0)
    if value(n)[0] <= RENT:
        return "unaffordable"
    lo,hi = 0,n
    while hi-lo>1:
        mid = (lo+hi)//2
        if value(mid)[0]>RENT:
            hi = mid
        else:
            lo = mid
    assert value(lo)[0]<=RENT<value(hi)[0]
    return hi, value(lo), value(hi)


def active(n, c, cost, share):
    # Buy one staged tie with k independent outcome checks at price
    # cost each. This exhausts deterministic fixed sample sizes. The
    # decision after the audit can use the actual observed margin.
    _, mass, _ = distribution(n,c)
    chance = mass[0]
    best = max(0.,chance*(n*GAP/2-FEE)-RENT)
    candidates = [(0.,0)]
    for k in range(1, int(share*best/cost)+1):
        j = np.arange(k+1)
        odds = abs(2*j-k)  # logit(RHO) = 1
        edge = n*GAP*(expit(odds)-.5)
        profit = np.maximum(0.,chance*(edge-FEE)-RENT)
        value = share*(binom.pmf(j,k,RHO)@profit)-cost*k
        candidates.append((float(value),k))
    return max(candidates)


def dynamic(n,c,cost,readable):
    """Sequential choice after one staged tie. Prior is evenly split."""
    _, mass, _ = distribution(n,c)
    gain = mass[0]*n*GAP
    toll = mass[0]*FEE+RENT
    known = max(0.,gain/2-toll)
    size = max(2,int(np.ceil(np.log(gain/cost)))+2)
    grid = np.arange(-size,size+1)
    p = expit(grid)
    act = (abs(p-.5) if readable else p-.5)
    stop = np.maximum(0.,gain*act-toll)
    perfect = known*(np.ones_like(p) if readable else p)
    assert max((perfect-stop)[[0,-1]])<cost
    next_up = (p*RHO+(1-p)*(1-RHO))[1:-1]
    def apply(value):
        cur = stop.copy()
        inside = next_up*value[2:]+(1-next_up)*value[:-2]-cost
        cur[1:-1] = np.maximum(cur[1:-1],inside)
        return cur
    lo,hi = stop.copy(),perfect.copy()
    for _ in range(10000):
        lo,hi = apply(lo),apply(hi)
        assert np.max(lo-hi)<1e-9
        if np.max(abs(hi-lo))<1e-10:
            return (float(lo[size]),float(hi[size]),
                    grid[(lo-stop)>1e-8].tolist())
    raise RuntimeError("unresolved")


def main():
    small()
    d = -log(2*sqrt(RHO*(1-RHO)))
    k = GAP*log(RHO/(1-RHO))
    print('D I', k,d,'thresholds',1/k,1/(2*d),1/d)
    for n in (16,4096,2**20):
        m, prob, error = distribution(n,4.)
        tie = prob[0]
        freq = prob@error
        no_gain = 1-(1-freq)**512
        amount = max(0.,tie*(n*GAP/2-FEE)-RENT)
        no_tie = (1-tie)**1024
        for h in [0.,1/6,.45]:
            print('minimum survivors, below, above at error',h,survives(n,4.,h))
        print('n m',n,m,'tie',tie,'error',freq,
              'gates at most',no_gain**2,1-(1-freq)**1024)
        print('tied service',amount,'archive no tie',no_tie,
              'regret bound',no_tie*amount/2,no_tie*amount,
              'per record',tie*amount/2,tie*amount)
        for share in (.5,1.):
            print('active setup bid and best length',share,active(n,4.,.1,share))
            print('sequential enclosure and continuation states',
                  dynamic(n,4.,.1,share==1.))


if __name__=='__main__':
    main()
