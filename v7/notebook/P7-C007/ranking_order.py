"""Forecast controller changes under matched acyclic and feedback budgets."""
from itertools import combinations,product
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse
import time
import numpy as np
from support import child,stamp,save_means
from paper_claim import CASES,basis

NAMES=['uniform','renewed','equal','credits','trial','first','ordered','circuit']
FRESH=['uniform','renewed','equal','credits','trial','closed','absent','slow','first','ordered','circuit']
D=4


def graphs():
    allg=[]
    for way in product(range(2),repeat=6):
        m=np.eye(D,dtype=int)
        for a,c in zip(combinations(range(D),2),way):
            m[a[c],a[1-c]]=1
        allg.append(m)
    g=np.stack(allg)
    degree=np.sort(g.sum(-1))
    chain=(degree==[1,2,3,4]).all(-1)
    loop=(degree==[2,2,3,3]).all(-1)
    assert chain.sum()==loop.sum()==24
    return np.concatenate([g,np.eye(4,dtype=int)[None],np.ones((1,4,4),dtype=int)]),np.where(chain)[0],np.where(loop)[0]


G,C,L=graphs()
# Encode which additional numerical weights may be consulted by each update.
IDS=G@(2**np.arange(4))


def data(g,rng,basis,count,jumble):
    hidden=np.tanh(g[:,0])
    w=np.broadcast_to(hidden,(count,4)).copy()
    r=rng.choice([-1.,-.25,0.,.25,1.],count)
    for i in range(12):
        r=np.where(rng.uniform(size=count)<.4,rng.choice([-1.,-.25,0.,.25,1.],count),r)
        see=(rng.uniform(size=count)<.7).astype(float)
        h=rng.uniform(-1.5,1.5,count)
        z=np.stack([see,r*see,r*0,h],1)@basis.T
        a=w@g[:,2:6].T+z@g[:,6:].T+g[:,1]
        w=np.tanh(a)
    if jumble:
        w=np.stack([rng.permutation(v) for v in w.T],axis=-1)
    see=(rng.uniform(size=count)<.7).astype(float)
    r=np.where(rng.uniform(size=count)<.4,rng.choice([-1.,-.25,0.,.25,1.],count),r)
    h=rng.uniform(-1.5,1.5,count)
    z=np.stack([see,r*see,r*0,h],1)
    a=w@g[:,2:6].T+(z@basis.T)@g[:,6:].T+g[:,1]
    return np.column_stack([w,see,r*see,h,np.ones(count)]),a


def learn(x,z):
    # Full frequency fit of inverse activations, using exact preactivations
    # to avoid clipping. Separate fit for each subset. No identity imposed.
    block=np.zeros((16,8,4))
    for i in range(1,16):
        cols=[j for j in range(4) if i>>j&1]+list(range(4,8))
        block[i,cols]=np.linalg.lstsq(x[:,cols],z,rcond=1.e-11)[0]
    return np.stack([block[u,:,j] for j,u in enumerate(IDS.T)],axis=-1)


def rates(coef,x,z):
    guess=np.tanh(x@coef)
    actual=np.tanh(z)
    d=(guess*actual).sum(-1)/(np.linalg.norm(guess,axis=-1)*np.linalg.norm(actual,axis=-1)).clip(1.e-13)
    return (np.arccos(d.clip(-1.,1.))/np.pi).mean(1)


def score(g,task,key,region,examples=192):
    rng=np.random.default_rng(key)
    orient=basis(region)
    hist=[data(g,rng,orient,n,mode) for n,mode in
          [(examples,False),(examples,True),(192,False),(192,True),(384,False),(384,True)]]
    out=[]
    for ix,name in enumerate(['ordinary','crossed']):
        coef=learn(*hist[ix])
        profile=rates(coef,*hist[ix+2])
        ca=C[np.argmin(profile[C])]
        cb=L[np.argmin(profile[L])]
        best=np.argmin(profile[:64])
        for j,mode in enumerate(['ordinary','crossed']):
            ell=rates(coef,*hist[4+j])
            ch,lp=ell[ca],ell[cb]
            # Majority performance and oracle comparators. Hindsight
            # minima isolate the loss from the architecture on these fits.
            def unit(v):
                return v/np.linalg.norm(v,axis=-1,keepdims=True).clip(1.e-12)
            x,y=hist[4+j]
            actual=unit(np.tanh(y))
            high,low=unit(np.tanh(x@coef[[ca,cb]]))
            sep=np.arccos(np.clip((high*low).sum(-1),-1.,1.))/np.pi
            win=.5+.5*(lp-ch)/max(sep.mean(),1.e-10)
            direction=unit(high-low)
            gap=(direction*actual).sum(-1)
            selected=np.argsort(-sep)[:len(x)//8]
            choice=np.mean(gap[selected]>0)
            value=gap[selected].mean()
            top=int(np.argmin(G[ca].sum(-1)))
            out.append(dict(learn=name,test=mode,loose=ell[65],independent=ell[64],
                            chain=ch,loop=lp,free=ell[best],
                            optchain=ell[C].min(),optloop=ell[L].min(),
                            order=ca,top=top,food=float(top==0),shell=float(top==1),
                            cert=float(top==2),port=float(top==3),
                            sep=sep.mean(),when=win,far=sep[selected].mean(),
                            bid=choice,cost=value,first=best,
                            speed=ch-lp,advantage=float(ch-lp>.01),
                            protected=float(G[best].sum(-1).min()==1),
                            faithful=float(ch<.05),joint=float(lp<.05)))
    for record in out:
        record.update(same_top=float(out[0]['top']==out[2]['top']),
                      same_order=float(out[0]['order']==out[2]['order']),
                      same_first=float(out[0]['first']==out[2]['first']))
    return out


def trial(job):
    key,i,task,g,region=job
    rng=np.random.default_rng(child(key,i,0))
    if task in ('ordered','circuit'):
        ix=C if task=='ordered' else L
        g=g.copy()
        g[:,2:6]*=G[ix[rng.integers(len(ix))]]
    vals=score(g,task,child(key,i,1),region)
    return [dict(task=task,seed=i,**x) for x in vals]


def run(root,pilot,jobs):
    name='ranks0' if pilot else 'ranks'
    key=5110 if pilot else 5111
    tasks=[]
    for tag in (NAMES if pilot else FRESH):
        control=tag in ('first','ordered','circuit')
        source='uniform' if control else tag
        with np.load(root/'scratch'/('claims_'+source+'.npz')) as f:
            pop=f['pop'][:,0 if control else -1]
        tasks.extend([(key,i,tag,g,CASES[source][5]) for i,g in enumerate(pop)])
    results=[]
    t=time.perf_counter()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for j,units in enumerate(pool.map(trial,tasks,chunksize=4)):
            results.extend(units)
            if j%240==0:
                print(j,len(tasks),round(time.perf_counter()-t,2),flush=True)
    stamp(root,name,**{k:[r[k] for r in results] for k in results[0]})
    save_means(root,name,results,('task','learn','test'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('--pilot',action='store_true')
    p.add_argument('--jobs',type=int,default=10)
    a=p.parse_args()
    run(a.src,a.pilot,a.jobs)
