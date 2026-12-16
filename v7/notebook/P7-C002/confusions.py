"""Personal price completion and held-out score for every balanced binary goal."""
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.special import expit

GOALS = np.zeros((252,10))
for j,goal in enumerate(combinations(range(10),5)):
    GOALS[j,list(goal)]=1.
assert (1-GOALS==GOALS[::-1]).all()


def confusion(y,f):
    return np.bincount(10*y+f.argmax(1),minlength=100).reshape(10,10)


def tables(work,source,width,seed,epochs=16):
    with np.load(work/f'read_{source}_{width}_{epochs}_{seed}.npz') as d:
        return confusion(d['y'],d['a']), confusion(d['v'],d['b'])


def open_panel(full):
    # Exactly recoverable from personal scores and output counts.
    return full+full.T, full.sum(axis=0)


def complete(t, counts):
    # Maximum entropy at fixed totals. Positive smoothing guarantees interior.
    d=t.shape[0]
    y=t.sum(1)-counts
    a=np.zeros(d)
    for _ in range(100):
        h=t*expit(a[:,None]-a[None,:])
        err=y-h.sum(1)
        if np.linalg.norm(err)<1.e-8:
            return h
        c=h*h.T/t
        L=np.diag(c.sum(1))-c
        u=np.linalg.solve(L+np.ones_like(L)/d,err)
        a+=u/max(1.,np.max(abs(u)))
    raise ArithmeticError(err)


def ask(full, ids):
    # Buy rows for ids. Opposite cells follow from the original public release.
    ix=np.setdiff1d(np.arange(len(full)),ids)
    a=full.copy()
    a[np.ix_(ix,ix)]=complete(*open_panel(full[np.ix_(ix,ix)]))
    return a


def pred(a):
    return a/a.sum(axis=0)


def gain(q,p,test,u=GOALS):
    # Change from q to p in expected gross reward, integrating out prices.
    d=u@(p-q)
    return (d*(u@test-.5*(u@(p+q))*test.sum(0))).sum(1)/test.sum()


def rank(panel):
    total=panel+panel.T
    edge=(total>0).astype(float)
    np.fill_diagonal(edge,0)
    return int(edge.sum()/2)-np.linalg.matrix_rank(np.diag(edge.sum(1))-edge)


def inspect(work,source,w,seed,epochs=16,smooth=.1):
    a,b=tables(work,source,w,seed,epochs)
    full=a+smooth
    t,n=open_panel(full)
    own=complete(t,n)
    assert np.allclose(own+own.T,t) and np.allclose(own.sum(0),n)
    p,q=pred(full),pred(own)
    replay=gain(q,p,a)
    test=gain(q,p,b)
    mix=gain(q,(p+q)/2,b)
    hard=gain(np.eye(10),q,b)
    err=t.copy()
    np.fill_diagonal(err,0)
    j=err.sum(1).argmax()
    ask1=gain(q,pred(ask(full,[j])),b)
    # Exact population projection toward full, used only to diagnose misses.
    norm=(((GOALS@(p-q))**2)*b.sum(0)).sum(1)/b.sum()
    assert np.allclose(mix,.5*test+.125*norm)
    return dict(source=source,width=w,seed=seed,smooth=smooth,correct=b.trace()/b.sum(),
                loops=rank(a),replay=replay.mean(),base=hard.mean(),direct=test.mean(),
                half=mix.mean(),part=ask1.mean(),win=(test>0).mean(),
                test_move=.5*norm.mean(),best=np.maximum(0.,test).mean())

def predicted_noise(t,n):
    # Null plug-in using only the public release. B maps pair tilts to row sums.
    f=complete(t,n)
    i,j=np.triu_indices(len(n),1)
    weight=(f[i,j]*f[j,i]/t[i,j])
    basis=np.eye(len(n))
    B=(basis[i]-basis[j]).T
    # The Laplacian pseudoinverse on contrasts. Positive smoothing.
    P=B*weight[None,:]
    C=np.diag(weight)-P.T@np.linalg.solve(P@B.T+np.ones((10,10))/10,P)
    risk=np.zeros((10,10))
    for k in range(10):
        ix=np.flatnonzero((i==k)|(j==k))
        e=np.where(j[ix]==k,1.,-1.)
        a=np.where(j[ix]==k,i[ix],j[ix])
        risk[np.ix_(a,a)]+=e[:,None]*C[np.ix_(ix,ix)]*e[None,:]/n[k]
    return .5*((GOALS@risk)*GOALS).sum(1)/n.sum()


def purchase(a,b,smooth=.1):
    total=a+smooth
    t,n=open_panel(total)
    q=pred(complete(t,n))
    p=pred(total)
    # Public noise and the optionally disclosed movement measured on the archive.
    noise=predicted_noise(t,n)
    move=.5*(((GOALS@(p-q))**2)*n).sum(1)/n.sum()
    beta=np.maximum(0.,1-noise/np.maximum(move,1e-18))
    pooled=max(0.,1-noise.mean()/max(move.mean(),1e-18))
    direct=gain(q,p,b)
    sq=.5*(((GOALS@(p-q))**2)*b.sum(0)).sum(1)/b.sum()
    f=lambda x:x*direct+x*(1-x)*sq
    return dict(correct=a.trace()/a.sum(),noise=noise,move=move,
                personal_price=move*beta*beta, pooled_price=move.mean()*pooled**2,
                direct=direct,half=f(.5),pooled=f(pooled),personal=f(beta),
                beta=beta,shared=pooled,norm=sq)
