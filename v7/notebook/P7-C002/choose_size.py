"""Can each customer use four weeks of its own file to pick a menu?"""
from pathlib import Path
import sys
import numpy as np

from rivals_test import (SITES,FAMILIES,S,C,N,SEEDS,archive,location)
from surcharge import assess
from school import save


def experiment(work,key):
    with np.load(work/f"rivals_{key}.npz") as banks:
        d=int(banks['delay'])
        options=[np.load(location(work,key,w))['update'] for w in [4,16,64]]
        for a in options:
            assert np.array_equal(a[...,C+1:],options[0][...,C+1:])
            assert np.array_equal(a[...,:S],options[0][...,:S])
        rivals=[banks[name+'_update'] for name in FAMILIES]
    z=options[0]
    x=np.concatenate([z[...,:S],z[...,C+1:]]+rivals+[a[...,S:C] for a in options],axis=-1)
    n,_,days,m=x.shape
    lo=m-3*(C-S)
    est,real,lengths=archive(x,d)
    gen=[np.random.default_rng([666249,j]) for j in SEEDS]
    side=np.stack([g.integers(2,size=(days+1)//2) for g in gen])
    left=np.stack([side,1-side],axis=-1).reshape(n,-1)[:,:days]
    rights=np.stack([left,1-left],axis=1)[:,:,d:]
    fees=np.stack([g.choice([.02,.04,.08],size=days) for g in gen])
    public=fees[:,None,np.arange(d,days,7)]
    keys=['outside','4','16','64','joint']
    for fee in [0.,.04]:
        flows=[]
        for i,name in enumerate(keys):
            items=np.arange(lo)
            if i in (1,2,3):
                items=np.r_[items,lo+(i-1)*(C-S)+np.arange(C-S)]
            if i==4:
                items=np.arange(m)
            use=items[(est[...,items]-fee*(items>=lo)).round(10).argmax(-1)]
            charge=public*(use>=S)+fee*(use>=lo)
            ix,iy,it=np.indices(use.shape)
            goal=real[ix,iy,it,use]-fee*(use>=lo)
            post=np.repeat(use,lengths,axis=2)
            a,b=np.indices(use.shape[:2])
            day=x[a[...,None],b[...,None],np.arange(d,days),post]-np.repeat(charge,lengths,axis=2)
            np.testing.assert_allclose(day.mean(2),np.average(goal,axis=2,weights=lengths),
                                       atol=1.e-7,rtol=0)
            flows.append(day)
        delta=np.array(flows)-flows[0]
        x0=delta[:,:,:,:28]
        after=delta[:,:,:,28:]
        pilot=(x0*rights[:,:,:28]).sum(-1)
        a,b=np.indices(pilot.shape[1:])
        observed=pilot.round(10).argmax(0)
        oracle=after.mean(3).argmax(0)
        for i,name in enumerate(keys+['pilot','ceiling','64-4']):
            share=(observed==i).mean() if i<5 else ''
            if i<5:
                cash=after[i]
            elif name=='64-4':
                cash=after[3]-after[1]
            else:
                cash=after[observed if name=='pilot' else oracle,a,b]
            yield dict(site=key,fee=fee,rule=name,selected=share,
                       changes='',agreement='',outside='',large='',**assess(cash))
        for entitlement in ['own','shared','complete','bought']:
            for horizon in (0,56):
                evidence=rights.copy()
                if entitlement=='shared':
                    evidence[:,1]=evidence[:,0]
                if entitlement=='complete':
                    evidence[:]=1
                # After a pilot, the 'bought' menu has only its own net return
                # compared with the known outside policy on audited days.
                visible=np.broadcast_to(evidence,delta.shape).copy()
                if entitlement=='bought':
                    visible[:,:,:,28:]=0
                held=[]
                income=[]
                for j in range(28,delta.shape[-1],7):
                    h=max(0,j-horizon) if horizon else 0
                    v=visible[...,h:j]
                    history=delta[...,h:j]
                    q=(history*v).sum(3)/v.sum(3).clip(min=1)
                    # Empty cells revert to that candidate's pilot estimate.
                    den=rights[...,:28].sum(2)
                    q=np.where(v.sum(3)>0,q,pilot/den)
                    plan=q.round(10).argmax(0)
                    held.append(plan)
                    income.append(delta[plan,a,b,j:j+7])
                    if entitlement=='bought':
                        visible[plan,a,b,j:j+7]=evidence[...,j:j+7]
                route=np.stack(held)
                result=np.concatenate(income,axis=-1)
                yield dict(site=key,fee=fee,rule=entitlement+str(horizon),selected='',
                           changes=(route[1:]!=route[:-1]).mean(),
                           agreement=((route[:,:,0]==route[:,:,1])&(route[:,:,0]!=0)).mean(),
                           outside=(route==0).mean(),large=(route==3).mean(),**assess(result))


if __name__=='__main__':
    root,dst=map(Path,sys.argv[1:])
    save(dst/'choose_size.csv',(r for site in SITES for r in experiment(root,site)))
