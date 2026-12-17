"""What single payment would help teach a population of other players?"""
from pathlib import Path
import numpy as np
import sys

METHODS=('victory','defeat','margin','swing','border','designed','same','moved',
         'known','neutral','untrained')
CONTEST=('common','moved','neutral','regional','tiles','contests','portfolio','sequence',
         'quota','coupled','stakes','lottery','blind','chosen','unpriced','regular',
         'supplied','neighbor','trained','trained_actions')
SUBJECTS=('own','full','other','full_other','weight','energy','utility','silent',
          'agreement','angle','overlap','revenue','acquire','decode','preference')


def contrasts(y):
    return (y[:,0]-y[:,1]).reshape(len(y),-1).astype(float)


def raw(y):
    return y.reshape(len(y),2,-1).astype(float)


def fit(x,p,penalty=.10,check=False):
    # Maximize summed squared correlations with a charge for large weights.
    d=x.shape[1]
    gram=x.T@x
    k=gram+penalty*np.trace(gram)/d*np.eye(d)
    cross=x.T@p
    l=np.linalg.cholesky(k)
    h=np.linalg.solve(l,cross)
    v,u=np.linalg.eigh(h@h.T)
    w=np.linalg.solve(l.T,u[:,-1])
    if check:
        np.testing.assert_allclose(w@k@w,1.,atol=1.e-10)
        np.testing.assert_allclose(cross@(cross.T@w),v[-1]*(k@w),atol=1.e-8,rtol=1.e-9)
    return w/np.linalg.norm(w)


def word(d,i,n,k):
    with np.load(d/f'community{i}.npz') as f:
        x=contrasts(f['y'])
        b=f['cash'].astype(float)
        a=f['alt'].astype(float)
        z=contrasts(f['goal'])
    rng=np.random.default_rng([38772,n,k,i])
    # Every community has a new coordinate system. No square name or
    # designer indication of how many cells matter is transmitted.
    q,_=np.linalg.qr(rng.standard_normal((n*n,n*n)))
    def block(p):
        return q@fit(x@q,p,check=True)
    common=block(b[:,:96])
    np.testing.assert_allclose(abs(common@fit(x,b[:,:96])),1.,atol=1.e-9)
    pm=rng.permutation(len(x))
    rows=[common,block(a[:,:96]),block(b[pm,:96])]
    rows.extend(block(p) for p in np.split(b,9,axis=1))
    rows.extend([block(np.sign(b[:,:96])),block(z[:,:1]),block(np.sign(z[:,:1])),
                 fit(x,b[:,:96],10.)])
    return np.stack(rows)


def read(d):
    with np.load(d/'cases.npz') as f:
        ref=np.eye(f['y'].shape[-1]**2)
        a=ref[f['fixed']].sum(0)/2.
        b=ref[f['other']].sum(0)/2.
        x=contrasts(f['y'])
        c=f['cash'].astype(float)
    return a,b,x,c


def invent(d,n,k):
    a,b,x,c=read(d)
    runs=np.stack([word(d,i,n,k) for i in (0,1)])
    runs=np.concatenate([runs,np.broadcast_to([a,b],(2,2,len(a)))],axis=1)
    assert runs.shape==(2,len(CONTEST)-2,n*n)
    return runs


def teach(d,params,i):
    with np.load(d/f'train{i}.npz') as f:
        y=f['y']
        b=f['b']
    cols=np.stack([params[i,0],params[0,0],params[i,1],params[i,-2],params[i,2]])
    payouts=(raw(y)@cols.T).astype('f')
    if i==0:
        assert np.array_equal(payouts[...,0],payouts[...,1])
    return y,np.concatenate([b,payouts],axis=-1)
