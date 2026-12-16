"""Independent conditional simulation for the post-training transfer residual."""
from pathlib import Path
import sys

import numpy as np
from weather import Student, features, PAY, PRI, MASS, gross, act, FEE
from retainer import COST, choose, evidence
from licenses import PAIRS, HORIZON, RATES
from school import save


def local(work,w,model=PAY):
    params=np.load(work/f'state_{w}.npz')
    method=params['choice']
    n=len(method)
    ix=np.arange(n)
    role=ix%2
    mu=PRI[role]
    fee=(method>=2)*COST
    learner=Student(np.random.default_rng(100),np.full((n,8),.5),w,'full','square')
    learner.params=[params[f'arr_{j}'] for j in range(4)]
    rng=np.random.default_rng(841102)
    volume=1024
    base=gross(mu[:,None,None])[...,0].mean(1)
    p=np.repeat(RATES,n//2)[:,None,None]
    conditional=np.zeros((n,6,3))
    utility=np.zeros_like(conditional)
    for q in range(3):
        for _ in range(1 if q==2 else volume):
            f=1. if q==2 else 1./volume
            if q<2:
                count=rng.multinomial(96,np.tile(MASS/2,2),size=n).reshape(n,2,2)
                obs=rng.binomial(count,model[0,role,q])
            for s in [0,1]:
                a=3*s+q
                if q==2:
                    x=np.zeros((n,10))
                else:
                    order=slice(None,None,1-2*s)
                    x=features(count[:,order],obs[:,order],np.full(n,q),'full')
                v=learner.read(x)[1]
                bid=evidence(v,v)[1][method%2,ix]
                read=choose(bid)
                take=bid.argmax(1)
                conditional[ix,a,read]+=f
                law=(1.-p)*PAY[s,role,take]+p*PAY[1-s,role,take]
                u=(act(v[ix,take],law)@MASS).mean(1)-base-FEE
                utility[:,a,0]+=f*(np.where(read<2,u,0.)-fee)
                utility[:,a,1]+=f*(u-fee)
                utility[:,a,2]+=f*(read==2)
    assert np.allclose(conditional.sum(-1),1.)
    return params['first'],method,conditional,utility


def occupancies(mat,x,t):
    # Sum the first t powers including I by repeated squaring.
    a=np.zeros_like(x)
    partial=np.broadcast_to(np.eye(6),mat.shape)
    while t:
        if t%2:
            a+=x@partial
            x=x@mat
        t//=2
        if t:
            partial=partial+mat@partial
            mat=mat@mat
    return a[:,0]


def report(work,w):
    first,method,k,u=local(work,w)
    n=len(first)
    ix=np.arange(n)
    selected=np.load(work/f'retainer_license_{w}.npz')['log']
    other=np.load(work/f'reverse_{w}.npz')['path']
    paths=[selected[:,method,:,ix].transpose(1,0,2),other[:,1].transpose(0,2,1)]
    assert paths[0].shape==paths[1].shape==(HORIZON,n,3)
    expected=u[:,:,0]
    d=dict(canonical=u[:,::3,1].mean(1),canonical_without_floor=expected[:,::3].mean(1),
           decline_l=u[:,::3,2].mean(1))
    for flip,key in [(0,'old'),(1,'move')]:
        # s specifies the virtual previous sign, t the next virtual sign.
        flipprob=np.repeat(RATES,n//2)
        same=np.arange(6)[:,None]//3==(np.arange(6)[None,:]//3^flip)
        t=np.where(same,1.-flipprob[:,None,None],flipprob[:,None,None])
        m=t*np.tile(k,(1,1,2))
        assert np.allclose(m.sum(2),1.)
        sign=first^flip
        q=paths[flip][0,:,2].astype(int)
        init=np.eye(6)[sign*3+q][:,None,:]
        weights=occupancies(m,init,HORIZON-1)/(HORIZON-1)
        assert np.allclose(weights.sum(1),1.)
        freq=weights.reshape(n,2,3)
        marg=freq.sum(1)
        pred=(weights*expected).sum(1)
        uncoupled=(marg*expected.reshape(n,2,3).mean(1)).sum(1)
        actual=paths[flip][1:,:,0].mean(0,dtype=float)-(method>=2)*COST
        d[key+'_pred']=pred
        d[key+'_actual']=actual
        d[key+'_null']=uncoupled
        d[key+'_coupling']=pred-uncoupled
        d[key+'_l']=marg[:,0]
        d[key+'_tv']=np.abs(freq-marg[:,None,:]/2).sum((1,2))/2
    d['observed']=d['move_actual']-d['old_actual']
    d['gap']=d['move_pred']-d['old_pred']
    d['sales']=d['move_null']-d['old_null']
    d['selection']=d['gap']-d['sales']
    d['prediction_error']=d['gap']-d['observed']
    d['canonical_delta']=d['canonical']-d['old_pred']
    # A common learned policy can disagree with itself after a transition.
    d['improves']=d['gap']>0
    for i,r in enumerate(RATES+['both']):
        use=np.arange(n)//(2*PAIRS)==i if i<2 else np.full(n,True)
        def se(y):
            pair=y[use].reshape(-1,PAIRS,2).mean(2)
            return np.sqrt(pair.var(axis=1,ddof=1).sum()/PAIRS)/len(pair)
        yield dict(width=w,rate=r,**{key:x[use].mean() for key,x in d.items()},
                   se_error=se(d['prediction_error']),se_gap=se(d['gap']),
                   se_canon=se(d['canonical_delta']))


if __name__=="__main__":
    work,out=map(Path,sys.argv[1:])
    save(out/'chain.csv',(row for w in [1,8] for row in report(work,w)))
