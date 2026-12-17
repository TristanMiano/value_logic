"""Who would pay for reversing a previously useful teaching goal?"""
from pathlib import Path
import sys
from collections import defaultdict
import numpy as np
from minority import (pool,GROUPS,CLIENTS,OFFERS,ROWS,N,C,SHARES,STYLES,BUDGET)
from book import table,grade

KEYS=tuple(range(301,557))
GRID=(0.,.025,.05,.10,.15,.20,.25,.35,.50,.75,1.)
SHARE=SHARES.copy()
SHARE[OFFERS.index('broad')]=sum(len(x) for x in np.array_split(np.arange(ROWS),2*N)[N:])/ROWS
LICENSE=SHARE>0
TUITION=np.array([0. if u in ('tactics','raw') else .4 for u in OFFERS])


def price(factor=1.):
    return TUITION+factor*(LICENSE+2*SHARE)


def choose(x,order):
    return order[np.arange(len(x)),np.take_along_axis(x,order,1).argmax(1)]


def envelope(pos,neg):
    # Endpoints of the upper envelope of payoffs as rival share changes.
    # Ties of parallel lines use the earlier menu item, consistent across rho.
    change=neg-pos
    winners=[]
    for j in range(C):
        lo,hi=0.,1.
        for k in range(C):
            diff=change[j]-change[k]
            rhs=pos[k]-pos[j]
            if abs(diff)<1.e-10:
                if rhs>1.e-10 or (k<j and abs(rhs)<1.e-10):
                    hi=-1
            elif diff>0:
                lo=max(lo,rhs/diff)
            else:
                hi=min(hi,rhs/diff)
        if hi-lo>1.e-9:
            winners.append((lo,hi,j))
    assert abs(sum(b-a for a,b,j in winners)-1.)<1.e-7
    return sorted(winners)


def decision(sale,outcome,order,factor):
    fee=price(factor)
    t=sale-fee
    z=outcome-fee
    good=choose(t,order)
    free=choose(np.where(LICENSE[None],-np.inf,t),order)
    best=z.mean(0).argmax()
    best_free=np.argmax(np.where(LICENSE,-np.inf,z.mean(0)))
    label=np.arange(len(t))
    earned=z[label,good]
    outside=z[label,free]
    return dict(supplier=good,buy=LICENSE[good]*1.,mass=SHARE[good],
                cost=fee[good],paid=earned,impression=t[label,good],
                restricted=outside,effect=earned-outside,upper=z.max(1),
                fixed=z[:,best],fixed_free=z[:,best_free]),best,best_free


def load(work,n,keys,out):
    records=[]
    for i in keys:
        file=work/'minority'/str(n)/f'{i}.npz'
        with np.load(file) as f:
            assert tuple(f['offers'])==OFFERS and tuple(f['clients'])==CLIENTS
            overlap,repeat,leaves=f['markers']
            out['inputs'].append(dict(n=n,index=i,overlap=int(overlap),
                repeat=int(repeat),leaves=int(leaves)))
            v={k:1000*f[k] for k in ('pay','practice','ceiling')}
            # Raw delta and actions must reproduce the unrounded claim.
            delta=f['delta'][:,None,None]
            y=f['actions']*delta
            check=500*y[:,:,:,512:].mean(3,dtype=np.float64)
            np.testing.assert_allclose(check,v['pay'],atol=1.e-4)
            np.testing.assert_array_equal(f['actions'][0,:,OFFERS.index('equal')],
                                          f['actions'][0,:,OFFERS.index('copy')])
            records.append(v)
    return {k:np.stack([row[k] for row in records]) for k in records[0]}


def analyze(work,n,keys,out,tests):
    y=load(work,n,keys,out)
    raw=y['pay']
    groups=raw@pool().T
    rivals=np.repeat([0.,1.],N)
    customers=[k+s for s in ('+','-') for k in CLIENTS]
    order=np.vstack([np.random.default_rng([44011,n,k]).permutation(C) for k in keys])
    vectors={}
    for j,m in enumerate(('random','strategic')):
        for k,b in enumerate(BUDGET):
            note=dict(n=n,law=m,examples=b)
            for u,g in enumerate(OFFERS):
                gains=groups[:,j,k,u]
                out['courses'].append(dict(**note,offer=g,fee=price()[u],fraction=SHARE[u],
                    **{key:gains[:,idx].mean() for idx,key in enumerate(GROUPS)}))
                for t,who in enumerate(customers):
                    a=raw[:,j,k,u,t]
                    out['jobs'].append(dict(**note,offer=g,customer=who,mean=a.mean(),sd=a.std(ddof=1),
                                            limit=y['ceiling'][:,j,t].mean()))
            for cost in (0.,1.,2.,4.):
                endpoints=groups[:,j,k].mean(0)-price(cost)[:,None]
                for l,h,f in envelope(endpoints[:,2],endpoints[:,4]):
                    out['envelope'].append(dict(**note,charge=cost,lower=l,upper=h,
                        supplier=OFFERS[f],share=SHARE[f],positive=endpoints[f,2],rival=endpoints[f,4]))
                for r in GRID:
                    weights=np.where(rivals==1,r/N,(1-r)/N)
                    trial=y['practice'][:,j,k]@weights
                    target=raw[:,j,k]@weights
                    choice,best,outside=decision(trial,target,order,cost)
                    histogram=np.bincount(choice.pop('supplier'),minlength=C)
                    out['choice'].append(dict(**note,r=r,charge=cost,best=OFFERS[best],
                        best_free=OFFERS[outside],**{s:v.mean() for s,v in choice.items()}))
                    if cost==1:
                        vectors[j,k,r]=choice
                        out['share'].append(dict(**note,r=r,**{s:h/len(keys) for s,h in zip(OFFERS,histogram)}))
    def add(tag,v,margin=0.,direction='>'):
        tests.append((f'n{n}_'+tag,v,direction,margin))
    def p(u,g='mixed',law=1,b=1):
        return groups[:,law,b,OFFERS.index(u),GROUPS.index(g)]
    eq='equal'
    for opp,cut in [('copy',5.),('count',0.),('tactics',0.),('flips',0.)]:
        add('over_'+opp,p(eq)-p(opp),cut)
    add('cheap',p('eighth')-p(eq),-1.)
    add('pressure',p(eq)-p('home')-p(eq,law=0)+p('home',law=0),5.)
    add('rival',p(eq,'rivals')-p('home','rivals'),10.)
    add('positive',p(eq,'positive')-p('home','positive'),1.,'<')
    add('narrow',raw[:,1,1,OFFERS.index(eq),3]-raw[:,1,1,0,3],1.)
    add('substitute',p('count','conditions')-p(eq,'conditions'))
    add('few',p('home','positive',b=0)-p(eq,'positive',b=0),1.)
    add('grow',p(eq)-p('home')-p(eq,b=0)+p('home',b=0))
    a,b,c=vectors[1,1,.5],vectors[1,1,0.],vectors[0,1,.5]
    add('purchase',a['buy'],.5)
    add('decline',a['buy']-b['buy'],.25)
    add('access',a['effect'])
    add('still',b['effect'])
    add('uniform',a['buy']-c['buy'],.30)


def main(work,pilot=False):
    tests=[]
    out=defaultdict(list)
    keys=tuple(range(4)) if pilot else KEYS
    for n in (8,12):
        analyze(work,n,keys,out,tests)
    assert len(tests)==34
    tag='pilot_m_' if pilot else 'market_'
    for k,rows in out.items():
        table(work,tag+k,rows)
    grade(work,tag+'tests',tests,keys)


if __name__=='__main__':
    main(Path(sys.argv[1]),'pilot' in sys.argv)
