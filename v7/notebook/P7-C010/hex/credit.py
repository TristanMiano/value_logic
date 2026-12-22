"""Find a teaching reward for service under other people's rules."""
import numpy as np
from economy import SCALE,ROLES,NAMES


def centered(x):
    return x.astype(float)-x.mean(1,dtype=np.float64,keepdims=True)


def find_task(hist,demand,weights=None):
    # Table on the eight outcome bands. Maximize weighted mean explained
    # fraction of action differences by one score with personal linear prices.
    # Form covariance, remove constant and other unsupported directions.
    x=centered(hist).reshape(-1,len(SCALE))
    y=centered(demand).reshape(len(x),-1)
    y/=np.linalg.norm(y,axis=0).clip(min=1e-12)
    if weights is None:
        weights=np.ones(y.shape[1])/y.shape[1]
    s,v=np.linalg.eigh(x.T@x)
    keep=s>s[-1]*1e-10
    basis=v[:,keep]/np.sqrt(s[keep])[None,:]
    proj=basis.T@x.T@y
    eig,modes=np.linalg.eigh((proj*weights)@proj.T)
    r=basis@modes[:,-1]
    # Sign is unconstrained by transfer. Give the winning half the
    # larger mean grade for this particular teacher.
    r*=np.sign((r@np.sign(SCALE))+1e-40)
    r/=np.max(abs(r))
    return r,float(eig[-1]),float(eig[-1]-eig[-2])


def extra(teacher,table,toss):
    # Same eight grades, same archive, measured population and real search.
    y=teacher['targets']
    a=teacher['histogram']
    coin=y[...,4]
    win=y[...,0]
    added=np.stack([a@table,a@toss,coin-coin.mean(1,keepdims=True),
                    win-win.mean(1,keepdims=True)],-1)
    return np.concatenate([y,added.astype('f')],axis=-1)


MENU=NAMES+('learned','blind','coin_gap','win_gap')
