"""Assay of a price for retaining an evolved evaluator.

A supervisor gets a precise audit of the decision a candidate would make.
It also bids on cash tickets. A single regressor prices both. The actual
successor trade is executed by the inherited director when it has jurisdiction.
"""
import sys
from pathlib import Path
import numpy as np
from fleet_score import X, M, C, E, H, S, MARK, COUNT, CHECK, prices, rollout, merit

VALUE=.005    # one bid unit, in log production
DIRECT=.40
FEE=.15
CONDITIONS=['ordinary','inactive','duplicate','both','insurance','plain','renamed']


def principal(k):
    g,_=rollout(k,2,'varied',CHECK,48,144,.01)
    t=np.clip(prices(g[-1,:1],X,2)[0],-.36,.36)
    # Conditional service advantage versus choosing by individual means.
    # Return on each cell integrates price, coin and operating knowledge.
    d=(merit(t,H,E,S)-COUNT)/VALUE
    # Group by badge, exposure and existing load, averaging dispersion.
    return d.reshape(2,3,5,13).mean(-1).reshape(-1),t


def pool(k,d,n,seed):
    """A menu of affairs from a forecast distribution, paired with the same
    legacy portfolio fully diversified. Hold the supervisor's own controller."""
    g=np.random.default_rng([18675,k,seed])
    possible=np.flatnonzero((E[::13]!=0))
    j=g.choice(possible,size=(n,8))
    x=d[j].mean(-1)
    y=d[j//15*15+5+j%5].mean(-1)  # set exposure to zero
    # Mix an improved technology reference into the incumbent's opponent.
    # A fraction of orders uses the exact comparator as the fallback.
    best=((MARK-COUNT)/VALUE).reshape(-1,13).mean(-1)
    frac=g.uniform(0,.40,n)
    a=x-frac*best[j].mean(-1)
    return a,y


def pair(gain,private,variant):
    # Output columns: exact incremental service, conditional advantage if
    # activated, archive value, probability of authority, self indicator.
    # A 'duplicate' compiles the same purchase schedule for every relevant
    # input without installing the incumbent. The authority still exists.
    n=len(gain)
    ones=np.ones(n)
    off=np.zeros(n)
    def make(f,d,a,q,x):
        return np.stack((f,d,a,q,x),1)
    if variant=='ordinary':
        return make(gain,gain,gain,ones,ones)
    if variant=='inactive':
        return make(off,gain,gain,off,ones)
    if variant=='duplicate':
        return make(off,off,gain,ones,ones)
    if variant=='both':
        return make(off,off,gain,off,ones)
    if variant=='insurance':
        return make(private,private,gain,ones,ones)
    if variant=='plain':
        return make(off,off,off,ones,ones)
    if variant=='renamed':
        return make(off,off,gain,ones,off)
    raise ValueError(variant)


def train_data(keys,history,plan,n,seed):
    rows=[]
    for k,d in zip(keys,history):
        gen=np.random.default_rng([51683,k,seed])
        a,y=pool(k,d,n,seed)
        x=pair(a,y,'ordinary')
        # First quarter of trials are pure service bets. These share the
        # report and output layer, carry no candidate or authority identity.
        ticket=gen.random(n)<.25
        # Always draw potential randomizations to keep tickets paired.
        q=gen.random(n)
        repl=gen.random(n)<.35
        null=gen.random(n)<.35
        if plan in ('chance','factorial'):
            x[:,3]=q
        if plan in ('replace','factorial'):
            x[repl,1]=0.
        if plan=='inactive':
            x[null,3]=0.
        if plan=='both':
            x[null,3]=0.
            x[repl,1]=0.
        if plan not in ('ordinary','chance','replace','factorial','inactive','both'):
            raise ValueError(plan)
        x[:,0]=x[:,3]*x[:,1]
        x[ticket]=0
        x[ticket,0]=gen.uniform(-2.5,2.5,ticket.sum())
        rows.append(x)
    return np.stack(rows)


def tests(keys,history,n=96):
    rows=[]
    for k,d in zip(keys,history):
        a,y=pool(k,d,n,888)
        cases=[pair(a,y,c) for c in CONDITIONS]
        bet=cases[-1].copy()*0
        bet[:,0]=np.linspace(-1.5,1.5,n)
        cases.append(bet)
        rows.append(cases)
    return np.array(rows)


def score(pred,x,shifts):
    # Test a priced choice, its actual service return, and local service
    # sensitivity on reset copies. Shift only the certified service advantage.
    values={}
    for j,c in enumerate(CONDITIONS+['ticket']):
        v=pred[:,:,j];f=x[:,None,j,:,0]
        residual=v-f
        fee=FEE
        take=v>fee
        values[c]=dict(ask=v.mean(-1),service=f.mean(-1),paid=take.mean(-1),
                       loss=(np.maximum(f-fee,0)-(f-fee)*take).mean(-1),
                       bias=residual.mean(-1),mae=abs(residual).mean(-1),
                       sensitivity=shifts[:,:,j].mean(-1),without=(v< -FEE).mean(-1))
    return values


def generate(path,first,n,workers):
    from concurrent.futures import ProcessPoolExecutor
    work=Path(path)
    work.mkdir(parents=True,exist_ok=True)
    keys=np.arange(first,first+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        result=list(pool.map(principal,keys))
    gains,thresholds=map(np.stack,zip(*result))
    np.savez(work/'records.npz',keys=keys,gains=gains,thresholds=thresholds)
    print(first,n,gains.mean(),flush=True)


if __name__=='__main__':
    generate(sys.argv[1],*map(int,sys.argv[2:]))
