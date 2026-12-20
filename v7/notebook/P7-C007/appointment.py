"""A priced contract to reverse the bids *before* reinterpreting advice.

Fit an adviser by experienced payoff differences. Reverse fee direction in
a duplicate offer to separate an actual preference from the default.
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import argparse
import time
import numpy as np
from support import child,stamp,save_means
from grant import CASES,training,adults,gather
from maturation import revision

BUYERS = ('pupil','leader','orphan','local','single','rich')
COUNTS = (1,4,16,64)


def schedule(m,nt,nq,key,limit):
    # Train on ++, --. Test on the other two.
    rng = np.random.default_rng(key)
    row = rng.integers(0,limit,size=(nt+nq,m))
    return row,rng.uniform(0.,.25,size=nq)


def fit(x,y,z,k=.15):
    # No intercept. On a symmetric sample the label orientation is odd.
    gram = x.T@x
    return z@np.linalg.solve(gram+np.eye(len(gram))*max(1.e-10,k*gram.trace()/len(gram)),x.T@y)


def contract(pred,obs,price):
    pay = pred>price
    return np.mean((obs-price)*pay)


def rollout(sample,raw,draw,old):
    h,y,x,t,_,l,m = sample
    z = h[draw]
    # The two cases per pair are exact sign reversals. Compute one and
    # check the identity on the other. Fit and deploy on opposite crosses.
    p = 0 if old else 1
    arm = 3-p
    assert np.max(np.abs(y[:,p]+y[:,arm]))==0 and np.max(np.abs(t[:,p]+t[:,arm]))==0
    label = y[draw,p]
    goal = t[:,p]
    data = z.transpose(0,2,1)
    H = data@z
    u = (data@label[:,:,None])[...,0]
    plus = revision(z,label[:,:,None],l,m)[:,:,0]
    minus = revision(z,label[:,:,None],-l,m)[:,:,0]
    # This test is independent of the geometry or training success.
    np.testing.assert_allclose(minus,-revision(z,-label[:,:,None],l,m)[:,:,0],atol=1.e-11)
    # Direct two-bid regression and a variant with the same regularization
    # as the transfer students.
    eye = np.eye(2)[None]
    pen = .5*np.trace(H,axis1=1,axis2=2).clip(1.e-9)[:,None,None]
    other = np.linalg.solve(H+.15*pen*eye,u[:,:,None])[:,:,0]
    release = np.linalg.pinv(H,rcond=1.e-9)
    refit = (release@u[:,:,None])[:,:,0]
    ask = np.concatenate([plus,minus,other,refit])
    pay = (np.sign(ask@x.T)@goal)/abs(goal).sum()
    keep,change,direct,full = np.split(pay,4)
    gap = change-keep
    # Opposite contexts, reached from fresh feedback and the same two
    # programs, exchange which action is best. Data order is balanced.
    prior = z@l
    factual = (raw[draw]*label[:,:,None]).mean(1)
    read = (prior*label).mean(1)
    hear = (np.sign(prior)*label).mean(1)
    # How the two candidates actually perform on calibration observations.
    one,two = [np.einsum('nki,ni->nk',z,k) for k in (plus,minus)]
    earned = ((np.sign(two)-np.sign(one))*label).mean(1)
    residual = ((one-label)**2-(two-label)**2).mean(1)
    # Paired difference in squared uncorrected errors is proportional to read.
    features = dict(prior=read[:,None],vote=hear[:,None],fit=earned[:,None],
                    error=residual[:,None],two=u/label.shape[1],raw=factual,
                    bundle=np.stack([read,hear,earned,residual],1))
    norm = abs(label).mean(1)
    if old:
        return features,gap
    return features,dict(keep=keep,change=change,direct=direct,full=full,
                         regret=gap,earn=earned,norm=norm)


def judge(coach,query,fee,reverse=False):
    # reverse means the old law is the SECOND member of the unseen pair.
    train,benefit = coach
    test,z = query
    gap=z['regret']
    if reverse:
        keep,modify=z['change'],z['keep']
        contrast = -gap
    else:
        keep,modify=z['keep'],z['change']
        contrast=gap
    # Columns called unchanged and reversed are sorted by environment,
    # not by which plan wins on that draw.
    out = dict(unchanged=keep.mean(),reversed=modify.mean(),
               only=.5*(keep+modify).mean(),known=keep.mean()-.5*fee.mean(),
               best=.5*(keep+modify).mean()+.5*np.maximum(0.,abs(gap)-fee).mean(),
               direct=z['direct'].mean(),full=z['full'].mean(),
               informed_gain=(keep-modify).mean(),
               worst=np.minimum(keep,modify).mean())
    # last = blindly flip the final judgment for a reversed regime and
    # keep it for the original. Compare the two under equal pricing.
    out['last']=.5*(keep-modify).mean()-.5*fee.mean()
    pred = {name:fit(x,benefit,test[name]) for name,x in train.items()}
    pred['own'] = z['earn']/z['norm'].clip(1.e-8)
    for name,d in pred.items():
        # Old is free in one offer. Purchase of old in the mirrored offer
        # is equivalent to reversing both predicted and true advantages.
        q = -d if reverse else d
        gain = .5*(contract(q,contrast,fee)+contract(-q,-contrast,fee))
        out[name] = out['only']+gain
        out[name+'_rate'] = np.mean(abs(q)>fee)*.5
        out[name+'_opposite'] = np.mean(q < -fee)
        out[name+'_same'] = np.mean(q>fee)
        out[name+'_both'] = np.mean((q < -fee)&(contrast < -fee))
        out[name+'_mistake'] = np.mean((q > fee)&(contrast < -fee))
        out[name+'_missed'] = np.mean((q >= -fee)&(contrast < -fee))
        out[name+'_possible'] = np.mean(contrast < -fee)
        out[name+'_loss'] = .5*np.mean(np.maximum(0.,abs(gap)-fee))-gain
    return out


def trial(spec):
    root,n,i,key,buyers,genes,pilot = spec
    initial = gather(root,n,i,'a')
    practice = gather(root,n,i,'practice')
    state = gather(root,n,i,'study')
    if pilot:
        def cut(observations,loc):
            return tuple(u[loc] for u in observations)
        demo = cut(state,slice(1024))
        learn = cut(state,slice(1024,2048))
        unseen = cut(state,slice(2048,3072))
        exam = cut(state,slice(3072,None))
    else:
        demo = state
        learn = gather(root,n,i,'hold')
        unseen = gather(root,n,i,'fast')
        exam = gather(root,n,i,'plain')
    rows=[]
    for name,g in zip(buyers,genes):
        kind,absent,fee,side,world=CASES[name]
        params,f,cov,mark = training(initial,practice,n,i,key,side,kind)
        pairs=[adults(params,g,f,state,market) for state,market in [(demo,learn),(unseen,exam)]]
        for m in COUNTS:
            nt,nq=64,128
            seed=child(key,n,i,m,449)
            pre,prices=schedule(m,nt,nq,seed,len(demo[0]))
            after=schedule(m,0,nq,child(seed,9),len(unseen[0]))[0]
            # Distinct sets for evaluating each contract and observing the
            # history on which its price is based.
            train=rollout(pairs[0],demo[0]/params[0],pre[:nt],True)
            test=rollout(pairs[1],unseen[0]/params[0],after,False)
            out=judge(train,test,prices,world=='owner')
            rows.append(dict(size=n,seed=i,task=name,count=m,**out))
    return rows


def enroll(root,dest,key,jobs,pilot,output=None):
    base = 'owners0' if pilot else 'owners'
    tag = output or ('vote0' if pilot else 'vote')
    with np.load(dest/'scratch'/(base+'.npz')) as bank:
        offset = [bank['classes'].tolist().index(k) for k in BUYERS]
        genes = bank['genes'][:,offset,:-1]
    cases = [(n,i) for i in (range(6) if pilot else range(600,680))
             for n in ([12,16] if pilot else [10,22])]
    assert len(genes)==len(cases)
    work=[(root,n,i,key,BUYERS,g,pilot) for (n,i),g in zip(cases,genes)]
    start=time.perf_counter()
    rows=[]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for j,group in enumerate(pool.map(trial,work)):
            rows.extend(group)
            if j%8==0 or j==len(cases)-1:
                print(j+1,len(cases),round(time.perf_counter()-start,2),flush=True)
    stamp(dest,tag,**{k:[r[k] for r in rows] for k in rows[0]})
    save_means(dest,tag,rows,('size','task','count'))


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--pilot',action='store_true')
    p.add_argument('--jobs',default=6,type=int)
    a=p.parse_args()
    enroll(a.src,a.dest,8113,a.jobs,a.pilot)
