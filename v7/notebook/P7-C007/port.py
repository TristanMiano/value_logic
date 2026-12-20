"""A market in which the physical bid cannot buy anything but can still do work."""
import argparse
from pathlib import Path
import time
import numpy as np
from numba import njit,prange,set_num_threads
from island import react,sphere,issue,spawn
from support import save_means,child,stamp,grade
from redenomination import cosine


@njit(cache=True)
def trade(pop,lag):
    n=len(pop)
    w=np.tanh(pop[:,:,0])
    update=np.empty_like(w)
    pay=np.zeros(n)
    flow=0.
    port=0.
    eye=np.eye(4)
    now=0.
    for d in range(40):
        a,b,p,q=np.random.rand(4)
        signal=1. if a<.5 else -1.
        if p<.55:
            signal*=0. if p<.275 else .25
        if d==0 or b<.25:
            port=.75 if q<.5 else -.75
        h=port-1.5*flow
        obs=issue(eye,1.,signal,0.,h)
        for j in range(n):
            react(pop[j],w[j],obs,update[j])
        w,update=update,w
        if not lag:
            now=signal
        flow=0.
        for _ in range(8):
            x=sphere()
            x[1]=0.
            value=x[0]+now*x[2]+h*x[3]
            avg=0.
            for j in range(n):
                y=w[j,0]*x[0]+w[j,2]*x[2]+w[j,3]*x[3]
                sign=1. if y>=0 else -1.
                pay[j]+=sign*value
                avg+=sign
            flow+=avg*x[3]/(8*n)
        now=signal
    return pay/320


@njit(cache=True,parallel=True)
def fork(base,seeds,lag,times):
    record=np.empty((len(seeds),len(times),4,10))
    for i in prange(len(seeds)):
        np.random.seed(seeds[i])
        pop=np.empty((56,4,10))
        for j in range(56):
            pop[j]=base[i]
        idx=0
        for epoch in range(times[-1]+1):
            v=trade(pop,lag)
            if epoch==times[idx]:
                record[i,idx]=pop[np.argmax(v)]
                idx+=1
            if epoch<times[-1]:
                pop=spawn(pop,v,1)
    return record


def revision(pop):
    mirror=pop.copy()
    mirror[:,1,:]*=-1.
    mirror[:,:,3]*=-1.
    return mirror


def learn(pop,seq):
    # Independent test histories, paired on external events. No new competition.
    w=np.tanh(pop[:,None,:,0])
    s=[]
    for signal,h in seq:
        x=np.stack([signal*0+1,signal,signal*0,h],-1)
        w=np.tanh(pop[:,None,:,1]+np.einsum('nij,nkj->nki',pop[:,:,2:6],w)
                  +np.einsum('nij,nkj->nki',pop[:,:,6:],x))
        s.append(w)
    return np.stack(s,2)


def audit(pop,seq,lag):
    w=learn(pop,seq)
    v=learn(revision(pop),seq)
    np.testing.assert_allclose(w*np.array([1,-1,1,1]),v,rtol=0.,atol=1.e-13)
    signal,h=np.asarray(seq).transpose(1,2,3,0)
    actual=np.concatenate([signal[:,:,:1]*0,signal[:,:,:-1]],axis=-1) if lag else signal
    target=np.stack([actual*0+1,actual,h],-1)
    def available(x):
        return x[...,[0,2,3]]
    def score(x):
        return cosine(available(x),target)
    base=score(w)
    def cut(j):
        y=pop.copy()
        y[:,:,2+j]=0.
        return learn(y,seq)
    q=cut(1)
    degraded=score(q)
    # Conditional on the first ever shell for food offer, at an independent fee.
    s=w[...,0]
    ok=s>0
    t=np.where(ok,np.clip(w[...,1]/s.clip(1.e-12),-1,1),0.)
    impact=base.mean((1,2))-degraded.mean((1,2))
    payment=np.abs(t).mean((1,2))
    high=(impact>.10)&(payment>.5)
    # A direct sum controls for different signs across agents.
    stats=dict(gain=base,drop=degraded,memory=impact,flip=score(v)-base,food=ok,
               price=t,different=payment,needed=high,market=2*actual*t,
               hinted=2*signal*t,opinion=np.abs(t.mean((1,2))),
               displace=np.arccos(np.clip(cosine(available(w),available(q)),-1.,1.))/np.pi)
    for c in [0,2,3]:
        stats['other'+str(c)]=base-score(cut(c))
    return {k:x.reshape(len(pop),-1).mean(1) for k,x in stats.items()}


def probes(n,key):
    rng=np.random.default_rng(key)
    x=rng.choice([0.,.25,-.25,1.,-1.],size=(40,n,48),p=[.275,.1375,.1375,.225,.225])
    ports=rng.choice([-.75,.75],size=x.shape)
    mask=rng.random(x.shape)<.25
    for d in range(1,40):
        ports[d]=np.where(mask[d],ports[d],ports[d-1])
    return list(zip(x,ports))


def run(src,out,n,key,jobs):
    set_num_threads(jobs)
    seeds=np.array([child(key,i) for i in range(n)],np.int64)
    seq=probes(n,key+1)
    rows=[]
    tests=[]
    times=np.array([0,120,600,1200])
    start=time.perf_counter()
    for name in ('bonus','cost','taught'):
        with np.load(src/'scratch'/('office_'+name+'.npz')) as f:
            assert len(f['seeds'])==n and f['stops'][-1]==1200
            base=f['pop'][:,-1]
            sources=f['seeds']
        items={}
        for lag in (0,1):
            branch=fork(base,seeds,lag,times)
            np.testing.assert_array_equal(branch[:,0],base)
            stamp(out,'port_'+name+str(lag),pop=branch,seeds=seeds,ancestor=sources)
            for j,age in enumerate(times):
                x=audit(branch[:,j],seq,lag)
                items[lag,age]=x
                for i,s in enumerate(seeds):
                    rows.append(dict(origin=name,lag=lag,age=age,seed=s,
                                     **{k:v[i] for k,v in x.items()}))
            print(name,lag,round(time.perf_counter()-start,2),flush=True)
        def compare(k,v,threshold,less=False,exact=False):
            tests.append((name+'_'+k,v,'<' if less else '>',threshold,exact))
        last=items[1,1200]
        first=items[1,0]
        free=items[0,1200]
        compare('learn',last['gain']-first['gain'],.14)
        compare('works',last['gain'],.91)
        compare('memory',last['memory'],.08)
        compare('takes_over',last['memory']-free['memory'],.065)
        compare('acquired',last['memory']-first['memory'],.06)
        compare('alone',free['memory'],.03,True)
        compare('both',last['needed'],.28,False,True)
        compare('charge',last['different'],.45)
        compare('today',abs(last['market']),.12,True)
        compare('tomorrow',abs(last['hinted']),.4)
    save_means(out,'ports',rows,('origin','lag','age'))
    stamp(out,'ports',**{k:[r[k] for r in rows] for k in rows[0]})
    grade(out,'idle',tests,seeds)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--count',type=int,default=128)
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--jobs',type=int,default=12)
    a=p.parse_args()
    run(a.src,a.out,a.count,a.key,a.jobs)
