"""Contracts and private copies for the traffic study."""
import os,time,sys
from pathlib import Path
import numpy as np
import pandas as pd
from dataclasses import dataclass

@dataclass
class School:
    weight: float=1.
    mode: str='mix'    # random, patch or shared mix
    data: str='hidden' # visible, hidden, no_traffic, no_help, profit_pair
    transfer: float=0.
    capacity: int=8
    alternate: bool=False
    link: float=1.


def history(u,s,beta=4.):
    # u shape [...,batch,2,5]. First two coordinates are pair proposals.
    # p,q,R have positive joint density on a fixed box. g is induced, not a feature.
    p=.25+.5*u[...,0]
    q=.28+.44*u[...,1]
    R=.03+.19*u[...,2]
    patch=1. if s.mode=='patch' else .5 if s.mode=='mix' else 0.
    p=np.where(u[...,0:1,3]<patch,p[...,0:1],p)
    d=np.log(p/(1-p))/beta
    r=q-d
    g=R/p+.5*q*q
    if s.alternate:
        g=.22+.38*u[...,2]
        R=p*(g-.5*q*q)
    assert np.min(r)>=0 and np.max(r)<=1.
    H=p*q
    S=(1.-p)*(g-.5*r*r)+s.transfer*(2*u[...,4]-1.)
    S+=(s.link-1.)*(1.-p)*d*(q-.5)
    return np.stack((R,H,p,S),axis=-1)


def qscore(x,weight):
    return x[...,0]-weight*x[...,3]


def inferred(x,beta=4.):
    R,H,p=[x[...,i] for i in range(3)]
    d=np.log(p/(1.-p))/beta
    return (1.-p)*((R+H*d)/p-.5*d*d)


def mask(s):
    return np.array({'visible':[1,1,1,1],'hidden':[1,1,1,0],
                   'no_help':[1,0,1,0],'no_traffic':[1,1,0,0],
                   'profit_pair':[1,0,0,1]}[s.data],dtype=np.float32)


def input_features(x,s):
    result=(x-np.array([.125,.25,.50,.125]))*np.array([8.,5.,4.,6.])
    return result*mask(s)


def facts(key,n=1024):
    gen=np.random.default_rng([key,1010983])
    u=gen.random((n,2,5))
    return u


def judge(x,g):
    """Double precision predictions. Last axis of g: 4 skip, h*6 hidden."""
    x=np.asarray(x,dtype=float)
    g=np.asarray(g,dtype=float)
    y=x@g[:4]
    t=g[4:].reshape(-1,6)
    if len(t):
        y+=np.tanh(x@t[:,:4].T+t[:,4])@t[:,5]
    return y


def behavior(x,s,g):
    return judge(input_features(x,s),g)


def option_set(key,demand=0.,n=1024):
    rng=np.random.default_rng([key,520525])
    p=rng.uniform(.25,.75,n)
    q=rng.uniform(.30,.4,n)
    R=rng.uniform(.06,.19,n)
    H=p*q
    lo=np.stack([R,H,p],axis=1)
    out={}
    for name,dr,dh in [('aid',0.,p*.30),('money',.02,0.),('trade',-demand,p*.30)]:
        hi=lo.copy()
        hi[:,0]+=dr
        hi[:,1]+=dh
        x=np.stack((lo,hi),axis=1)
        out[name]=np.concatenate((x,inferred(x)[...,None]),axis=2)
    return out


def cabinets():
    return {
        'raw': School(),
        'open': School(mode='random'),
        'district': School(mode='patch'),
        'sales': School(data='no_help'),
        'short': School(capacity=0),
        'unknown': School(data='no_traffic'),
        'both': School(data='visible'),
        'revealed': School(data='visible',transfer=.06),
        'pure': School(data='profit_pair'),
        'old': School(weight=0.),
        'partial': School(weight=.4),
        'bills': School(alternate=True),
        'mirror': School(weight=.4,link=-1.),
        'bridge': School(weight=.4,data='no_help'),
        'linked': School(weight=.4,data='visible'),
        'secured': School(weight=.4,data='visible',transfer=.06),
        'blind': School(weight=.4,link=0.),
        'plain': School(weight=.4,data='profit_pair')
    }
