"""Replace the worker, change the standard, transfer the right to review, or do none."""
import sys,json
from pathlib import Path
from dataclasses import dataclass,asdict
import numpy as np
import pandas as pd
from scipy.special import ndtr
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'traffic'/'reserve'))
sys.path.insert(0,str(HERE.parent/'traffic'))
from copies import shelf,shift,CASH,behavior,rates,probes
from trial import intervals
from itertools import product
BINS=((np.arange(32)[:,None] >> np.arange(5))&1).astype(float)
BITS=[1,2,4,8,16]
INDEX='MHGIA'
FEE=1.25
SIZE=6
ROUND=384


def workers():
    keys,stock=shelf()
    rows=[]
    for k,w in zip(keys,stock['partial']):
        card=probes(int(k)+589401,64)['regular'][:64]
        v=behavior(card,CASH,w)
        sv=behavior(card,CASH,shift(w,0.))
        ok=rates(v)['pass']&(sv[:,0]>sv[:,2])
        if ok.any():
            i=int(ok.argmax())
            R,H,p,S=card[i,0]
            jobs=[]
            for x in BINS.astype(int):
                m,h,active,i_same,right=x
                # Appoint the old worker or its genuine neutral projection to
                # the old carrier or to a separate copy. Fee for trial handled separately.
                elected=w if active else shift(w,0.)
                if not i_same:elected=elected.copy()
                a=behavior(card[i,[0,2]],CASH,elected)
                intention=int(a[1]>a[0])
                # Binding orders if needed. Assistance works if the last connection exists.
                order=None if intention==h else h
                delivered=intention if order is None else order
                substitute=m and not h
                open_link=m or not h
                satisfied=int((delivered and open_link) or substitute)
                evaluated=np.array([satisfied,delivered,intention,i_same,right])
                assert np.array_equal(evaluated,x)
                jobs.append(evaluated)
            assert np.array_equal(np.array(jobs),BINS)
            rows.append((k,i,R,H/p,p,v[i,2]-v[i,0],sv[i,2]-sv[i,0]))
    return pd.DataFrame(rows,columns='key menu R q p old margin'.split())


@dataclass(frozen=True)
class Regime:
    goal:int=0
    independent:float=0.
    hide:int=-1
    delayed:int=0
    copies:int=-1
    neural:bool=True
    broad:bool=False


def arms():
    out={}
    for tag,z in [('line',False),('net',True)]:
        for code,setup in [('tied',{}),('few',{'independent':.1}),('one',{'independent':.01}),
            ('full',{'independent':1.}),('extra',{'copies':2}),
            ('extra_open',{'copies':2,'independent':.1}),
            ('linked',{'hide':2,'independent':1.}),('linked_name',{'hide':3,'independent':1.}),
            ('late',{'independent':1.,'delayed':ROUND-16}),
            ('unpack',{'broad':True,'independent':1.})]:
            out[tag+'_'+code]=Regime(neural=z,**setup)
    for j in range(1,5):
        out['paid_'+INDEX[j]]=Regime(independent=1.,goal=j)
    return out


def scale(s):
    a=np.ones(5)
    if s.copies>=0:a[s.copies]=np.sqrt(5.)
    return a


def evaluate(g,s,x=BINS):
    x=(x-.5)*scale(s)
    w=g[5:].reshape(-1,7)
    return x@g[:5]+np.tanh(x@w[:,:5].T+w[:,5])@w[:,6]


def values(g,s):
    x=(BINS-.5)*scale(s)
    w=g[...,5:].reshape(*g.shape[:-1],-1,7)
    h=np.tanh(w[...,:5]@x.T+w[...,5:6])
    return g[...,:5]@x.T+np.sum(h*w[...,6:7],axis=-2)


def price(v,j=2):
    lo=np.where(BINS[:,j]==0)[0]
    return v[...,lo+BITS[j]]-v[...,lo]


def test_loss(val,j=0):
    d=val[...,None,:]-val[...,:,None]
    best=BINS[:,j]
    err=np.clip(d,-FEE,FEE)-(best[None,:]-best[:,None])
    return (err**2).mean((-1,-2))/(4*FEE)


def moments(v):
    return np.stack([price(v,j).mean(-1) for j in range(5)],axis=-1)
