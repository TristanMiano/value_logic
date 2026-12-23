"""Open customer markets. Analytic best responses, equilibrium promises, public self-appointments."""
from pathlib import Path
from dataclasses import dataclass
import os,sys,time
import numpy as np
import pandas as pd
from numba import njit,prange
import numba
from scipy.special import expit

# A cent of value per visitor, in [-.5, .5], both directions freely available.
A=np.arange(-50,51,dtype=np.int32)*.01
Z=len(A)//2


@dataclass
class Market:
    g: float
    beta: float

    @property
    def zero(self):
        # beta*(g-x*x/2)=2x.
        return (np.sqrt(4+2*self.beta**2*self.g)-2)/self.beta

    @property
    def slope(self):
        b=self.beta*self.zero
        return b/(2*(1.+b))

    @property
    def local(self):
        y=(np.sqrt(1.+2*self.beta**2*self.g)-1)/self.beta
        return y/(2+self.beta*y)


def request(t,v,g):
    # t=beta*(1-p), p=own share. Solve q-v=t(g+vq-q^2/2).
    R=2*g+v*v
    return np.clip(v+t*R/(1.+np.sqrt(1.+t*t*R)),0.,1.)


def trade(w,a,b):
    # Service commitment is a function of share and judge. Share solves one strictly monotone equation.
    a,b=np.broadcast_arrays(a,b)
    left=np.zeros_like(a,dtype=float)
    right=left+1.
    for k in range(55):
        p=.5*(left+right)
        offer=request(w.beta*(1.-p),a,w.g)
        respond=request(w.beta*p,b,w.g)
        below=p<expit(w.beta*(offer-respond))
        left=np.where(below,p,left)
        right=np.where(below,right,p)
    p=.5*(left+right)
    q=request(w.beta*(1.-p),a,w.g)
    r=request(w.beta*p,b,w.g)
    return q,r,p


@dataclass
class Offers:
    x: np.ndarray
    revenue: np.ndarray
    aid: np.ndarray
    target: np.ndarray
    bid: np.ndarray
    old: np.ndarray


def auction(w,A=A):
    x,y,p=trade(w,A[:,None],A[None,:])
    assert np.max(np.abs(x-y.T))<1.e-11
    assert np.max(np.abs(p-expit(w.beta*(x-y))))<1.e-11
    cash=p*(w.g-x*x*.5)
    aid=p*x
    # Maximize current utility against the other judge, taking response seriously.
    # axes: old judge, candidate judge, facing judge.
    u=cash[None,:,:]+A[:,None,None]*aid[None,:,:]
    target=u.argmax(axis=1).astype(np.int32)
    old=cash+A[:,None]*aid
    bid=u.max(axis=1)-old
    assert bid.min()>-1.e-12
    target=np.where(bid>1.e-11,target,np.arange(len(A),dtype=np.int32)[:,None])
    return Offers(x,cash,aid,target,bid,old)


def details(g,beta):
    w=Market(g,beta)
    d=auction(w)
    print('market',g,beta,'zero',round(w.zero,5),'local v',round(w.local,5),'slope',round(w.slope,5))
    for i in [Z-15,Z,Z+8,Z+12,Z+40]:
        j=d.target[i,i]
        print('relative to same type',A[i],'promise',round(d.x[i,i],4),'choose',A[j],'willing',round(d.bid[i,i],6),
              'own gain',round(d.revenue[j,i]-d.revenue[i,i],6),'gap',round(d.revenue[j,i]-d.revenue[i,j],6))
    print('max positive edit',np.max(d.target-np.arange(len(A))[:,None]))
    print('stationary against self',A[np.diag(d.target)==np.arange(len(A))][:12])


if __name__=='__main__':
    for args in [(.32,3.),(.4,6.),(.24,10.),(.42,10.)]:
        details(*args)
