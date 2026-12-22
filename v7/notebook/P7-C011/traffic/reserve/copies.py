"""Change the forecast, change the weights, or change a judge's options."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from turn import *
from trial import intervals, START, K
HERE=Path(__file__).resolve().parent
CASH=School(weight=.4)
ETAS=np.array([-1.,0.,1.])


def shelf(folder=None,stage=768):
    f=Path(folder) if folder else HERE.parent/'tables'
    z=np.load(f/'selected.npz')
    idx=int(np.flatnonzero(z['stages']==stage)[0])
    return z['keys'],dict(zip(z['names'],z['genome'][idx]))


def shift(w,eta):
    """Row-wise affine projection or reflection. Supports leading dimensions."""
    g=np.array(w,dtype=float)
    def flip(x):
        x[...,2]+=x[...,1]*.625*(1.-eta)
        x[...,1]*=eta
    flip(g)
    flip(g[...,4:].reshape(g.shape[:-1]+(-1,6)))
    return g


def ledger(x,eta):
    y=np.array(x,dtype=float)
    y[...,1]=eta*x[...,1]+.5*(1.-eta)*x[...,2]
    y[...,3]=inferred(y)
    return y


def gain(d,v):
    return np.maximum(d,0.)-d*(v>0.)


def diff(x):
    return x[...,1]-x[...,0]


def tasks(key,n):
    rng=np.random.default_rng([key,221763])
    x=history(rng.random((n,2,5)),CASH)
    return x


def wallets(w,x):
    """Regret and benefit of each amendment against each settlement."""
    x=np.asarray(x)
    history=[]
    for eta in ETAS:
        y=ledger(x,eta)
        v=behavior(x,CASH,shift(w,eta))
        v2=behavior(y,CASH,w)
        assert np.max(abs(v-v2))<1e-10
        history.append((diff(qscore(y,.4)),diff(v)))
    returns,offers=np.array(history).transpose(1,0,2)
    return returns,offers


def pilot(x,w):
    d,t=wallets(w,x)
    acc=np.mean((d[:,None]>0.)==(t[None,:]>0.),axis=-1)
    rg=np.mean(gain(d[:,None],t[None,:]),axis=-1)
    return acc,rg
