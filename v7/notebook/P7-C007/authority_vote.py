"""Quote the *same* choice of authority in kind, as certificates, and as food."""
from pathlib import Path
import argparse
import numpy as np
from paper_claim import CASES,basis
from support import stamp,save_means
from redenomination import cosine

TASKS=('uniform','renewed','trial','rareReview','equal','credits','tax','reverse')
FEES=(.005,.02,.05)
C=4/(3*np.pi)


def load(src,tag):
    with np.load(src/'scratch'/('claims_'+tag+'.npz')) as f:
        assert f['stops'][-1]==1200
        return f['pop'][:,-1],f['seeds']


def trajectory(pop,name):
    u=basis(CASES[name][5])
    h,r=np.meshgrid([-.75,.75],[0.,-.25,.25,1.,-1.],indexing='ij')
    w=np.tanh(pop[:,None,None,:,0])
    def step(w,r):
        x=np.stack([h*0+1,h*0+r,h*0,h],-1)@u.T
        return np.tanh(pop[:,None,None,:,1]+np.einsum('nij,nhtj->nhti',pop[:,:,2:6],w)+
                       np.einsum('nij,htj->nhti',pop[:,:,6:],x))
    for _ in range(8):
        w=step(w,1.)
    v=step(w,r)
    w=v.copy()
    for _ in range(15):
        w=step(w,r)
    return h,r,v@u,w@u


def instrument(w):
    return C*w/np.linalg.norm(w,axis=-1,keepdims=True).clip(1.e-12)


def ledger(w,award):
    swap=w.copy()
    swap[...,1]=w[...,2]+award*w[...,0]
    return swap


def revenue(w,d):
    return (w*d).sum(-1)


def bids(w,h,r,extra,a,b,fee,sanity=False):
    real=np.stack([h*0+1,r+extra,r,h],-1)
    delta=instrument(a)-instrument(b)
    convert=ledger(w,extra)
    # No division for the actual choices. Compare the offered mean
    # difference directly plus/minus the physical fee.
    s=w[...,0]
    cost=fee*s
    old=revenue(w,delta)
    alt=revenue(convert,delta)
    truth=revenue(real,delta)
    abc=delta.copy()
    abc[...,0]+=extra*delta[...,1]
    abc[...,2]+=delta[...,1]
    abc[...,1]=0.
    np.testing.assert_allclose(revenue(w,abc),alt,atol=1.e-11)
    np.testing.assert_allclose(revenue(real,abc),truth,atol=1.e-11)
    if sanity:
        l=C*(1-cosine(w,convert))
        np.testing.assert_allclose(old,l*np.linalg.norm(w,axis=-1),atol=1.e-10)
        np.testing.assert_allclose(alt,-l*np.linalg.norm(convert,axis=-1),atol=1.e-10)
    positive=s>0
    preserve=positive&(old>cost)
    depose=positive&(alt < -cost)
    cross=preserve&depose
    reject=(truth < -fee)
    no=(~preserve)&(alt>cost)&positive&(old < -cost)
    # Each contract on mean choices paid in its stated currency.
    # Average external gain remembering that either menu can set the default.
    def excess(x):
        return .5*((x>cost)*(truth-fee)+(x < -cost)*(-truth-fee))*positive
    # Does the present trader get the actual prices right?
    present=(abs(w[...,2]-r*s)<.2*s)&positive
    active=(abs(w[...,1]-(r+extra)*s)<.2*s)&positive
    valid=(present.all(2)&active[:,:,3:].all(2))[:,:,None]
    swap=(w[...,1]>.35*s)&(w[...,1]-w[...,2]>.35*s)&positive
    harmful=cross&reject
    return dict(cash=reject,both=cross,loss=harmful,other=no,
                known=(harmful&valid),strict=(harmful&valid&swap),
                aware=valid&swap,clear=harmful&present,adequate=present,
                retain=preserve,hand=depose,better=preserve&(truth>fee),
                wish=preserve&reject,bad=depose&(truth>fee),
                regret=np.maximum(0.,abs(truth)-fee)*.5-excess(old),
                gain=excess(alt)-excess(old),oracle=np.maximum(0.,abs(truth)-fee)*.5,
                fine=positive,incumbent=truth)


def run(src,other,out,pilot):
    def read(tag,rival=False):
        pop,keys=load(other if rival else src,tag)
        if rival and pilot:
            pop=np.roll(pop,1,axis=0)
        return keys,trajectory(pop,tag)
    opposition={name:read(name,True) for name in ('equal','uniform','credits')}
    rows=[]
    for label in TASKS:
        keys,(h,r,w,x)=read(label)
        care=CASES[label][4]
        for stage,y in enumerate([w,x]):
            people={name:data[2+stage] for name,(_,data) in opposition.items()}
            people.update(copy=ledger(y,care),merge=ledger(y,0.))
            for name,z in people.items():
                for fee in FEES:
                    effects=bids(w,h,r,care,y,z,fee,name=='copy' and stage==0)
                    for j in (0,1):
                        q={k:v[:,:,j].mean(1) for k,v in effects.items()}
                        for i,key in enumerate(keys):
                            rows.append(dict(task=label,rival=name,day=1+stage*15,
                                             price=fee,rate=r[0,j],seed=key,
                                             **{k:v[i] for k,v in q.items()}))
    tag='quotes0' if pilot else 'quotes'
    stamp(out,tag,**{k:[r[k] for r in rows] for k in rows[0]})
    save_means(out,tag,rows,('task','rival','day','price','rate'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('rivals',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    run(a.src,a.rivals,a.output,a.pilot)
