"""Different explanations of identical news. C009 paired teaching test."""
import sys
from pathlib import Path
from itertools import combinations
import numpy as np
from common import grade, table, check_finite
from archive import gain
from overlap import predict, valuation, study
from fit_prices import radius
from editions import (prepare, frozen, initial, deck, TIMES, field, additions, features,
                      table_of_offers, DRAWS, coefficients, goal)
from school import cka, tests, basis, ALL

WIDTHS=(20,48)
SIZES=(64,512,4096)
ARMS=('independent','overlap')
LABELS=('start','paired')+tuple(arm+str(n) for arm in ARMS for n in SIZES)


def add(old,extra):
    return tuple(x+y for x,y in zip(old,extra))


def follow(seed,role,start,h,p,hi,lo,mixes=None):
    live=tuple(a[:,:,role] for a in start)
    w=[coefficients(live)]
    scan=slice(1,None) if role else slice(0,1)
    f,g=[a[:,:,scan].reshape(*a.shape[:2],-1,a.shape[-1]) for a in (hi,lo)]
    for i,(lo_t,hi_t) in enumerate(zip(TIMES,TIMES[1:]),1):
        idx,_,success,*_=field(seed,p,role,i,lo_t,hi_t-lo_t)
        weight=.5*np.ones((1,*idx.shape))
        delta=add(additions(f,success,weight,idx),additions(g,success,weight,idx))
        live=add(live,delta)
    w.append(coefficients(live))
    benefit=gain(p,goal(seed))
    a,b=.5+benefit,.5+.5*benefit
    samples=[]
    for rep in range(DRAWS):
        r=np.random.default_rng([seed,role,rep,77154])
        ix=r.integers(len(p),size=max(SIZES))
        trials=(r.binomial(32,a[ix])-r.binomial(32,b[ix]))/32
        samples.append((ix,trials))
    idx,y=map(np.stack,zip(*samples))
    order=1 if role else 0
    def make(d,report):
        return features(h,d,.5,report,order,'complete')
    contrasts=[]
    for high,low in [(1.,0.),(.5,.5)]:
        contrast=make(high,a)-make(low,b)
        # Exact same panel, successes and costs. Only original receipt
        # and its interactions with hidden features distinguish arms.
        np.testing.assert_allclose(contrast[0,0,:,3],benefit,atol=1e-12)
        if high==low:
            assert not np.delete(contrast,3,-1).any()
        contrasts.append(contrast)
        if mixes is not None:
            continue
        for n in SIZES:
            extra=additions(contrast,y[:,:n],np.ones((1,DRAWS,n)),idx[:,:n])
            w.append(coefficients(add(live,extra)))
    if mixes is not None:
        w=[]
        for count in mixes:
            bank=live
            for x,z in zip(contrasts,[slice(count,None),slice(None,count)]):
                if y[:,z].shape[1]:
                    change=additions(x,y[:,z],np.ones_like(y[None,:,z]),idx[:,z])
                    bank=add(bank,change)
            w.append(coefficients(bank))
    return np.stack(w)


def one(seed,out,width):
    frozen_layers=frozen(out,seed,width)
    render=prepare(frozen_layers,seed,('panel',))
    p=table_of_offers(seed)
    h=render(p)
    hi,lo=deck(seed,h,p,'complete')
    start=initial(seed,render,2,'complete',0.)
    w=np.stack([follow(seed,r,start,h,p,hi,lo) for r in range(2)],3)
    if seed<451002:
        ref=study(seed,render,p,hi,lo,2,0.)
        np.testing.assert_allclose(w[:2],ref[[0,2]],atol=1.e-10,rtol=1.e-10)
    full=h[:,:,[1]]
    predicted,old=predict(full,w,0.)
    align=[cka(basis(frozen_layers,tests(seed),layer)) for layer in (1,2)]
    result=[]
    for g,correct in enumerate((False,True)):
        actual=[]
        for i,sign in enumerate((0,1,-1)):
            v=w[:,:,:,int(i>0)]
            first=valuation(full,v,.5,.5,.5,.75,sign,correct)
            second=valuation(full,v,.25,.5,0.,.875,-sign,correct)
            actual.append(first-second)
        q=np.stack(actual,-1)
        np.testing.assert_allclose(q,predicted[...,1-g],atol=1.e-11,rtol=0.)
        centers=np.stack([q[...,0],q[...,1:].mean(-1)],-1)
        prices=np.concatenate([.8*old[...,:2,:2],centers[...,None]],-1)
        rho=radius(prices)
        split=abs(prices[...,0,:]-prices[...,1,:]).max(-1)*.5
        if correct:
            np.testing.assert_allclose(split,rho,atol=1.e-11)
        buy=q>.02
        report=old[...,:2,3].mean(-1)
        data=dict(tolerance=rho,gap=split,personal=radius(prices[...,:1,:]),
                  fit=rho<=.05,both=buy[...,:2].all(-1),buy=buy[...,0],hire=buy[...,1],
                  reverse=buy[...,2],price=centers.mean(-1),weight=report,
                  paid_loss=.145*buy[...,:2].mean(-1),
                  all_orders=np.broadcast_to(buy[...,:2].all((-1,-2))[...,None],report.shape))
        stats={k:v.mean((1,2)) for k,v in data.items()}
        stats['disagree']=np.mean([abs(q[:,0,i].clip(-.5,.5)-q[:,0,j].clip(-.5,.5)).mean(-1)
                                   for i,j in combinations(range(3),2)],0)
        for l in (0,1):
            stats[f'cka{l+1}']=np.full(len(LABELS),align[l][ALL.index('panel')])
        result.append(stats)
    return {k:np.stack([v[k] for v in result],-1) for k in result[0]}


def run(out,start=451000,count=192):
    keys=np.arange(start,start+count)
    grid=[]
    for key in keys:
        grid.extend(one(key,out,w) for w in WIDTHS)
        if key%32==0:
            print(key,flush=True)
    d={k:np.stack([z[k] for z in grid]).reshape(count,2,len(LABELS),2) for k in grid[0]}
    check_finite(*d.values())
    rows=[]
    for i,j,g in np.ndindex(2,len(LABELS),2):
        stats={k:x[:,i,j,g].mean() for k,x in d.items()}
        rows.append(dict(width=WIDTHS[i],stage=LABELS[j],feature=('product','joint')[g],**stats))
    table(out,'credit',rows)
    checks=[]
    for j,width in enumerate(WIDTHS):
        def v(k,stage='paired',g=0):
            return d[k][:,j,LABELS.index(stage),g]
        def rise(k):
            return v(k,'overlap4096')-v(k,'independent4096')
        def ask(k,z,t):
            checks.append((k+str(width),z,'>',t))
        ask('tolerance',v('tolerance')-v('tolerance','start'),.010)
        ask('closer',v('gap','start')-v('gap'),.005)
        ask('feature',v('fit',g=1)-v('fit'),.70)
        ask('desire',v('both'),.35)
        ask('weight',rise('weight'),.50)
        ask('orders',-rise('both'),.25)
        ask('repair',-rise('tolerance'),.025)
        ask('adequate',v('fit','overlap4096'),.75)
    grade(out,'credit_tests',checks,keys)


if __name__=='__main__':
    run(Path(sys.argv[1]))
