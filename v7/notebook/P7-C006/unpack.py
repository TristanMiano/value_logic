"""Infer unnamed linear contributors from a learned price or from free
binary choices alone. No access to training labels, weights or gradients.
"""
from itertools import permutations
import numpy as np
from numba import njit
from deputy import inquiries

A,B,S=inquiries()
RING=(A-B)[S['ring']]
X=RING[:,:2]
P=len(X)
PERM=np.array(list(permutations(range(3))))


def gram():
    # Inverse of the 2 x 2 design Gram on every circular arc of length
    # >=4. The covariance of x times y also wraps around (both flip sign).
    z=np.tile(X,(2,1))
    G=np.r_[np.zeros((1,2,2)),(z[:,:,None]*z[:,None,:]).cumsum(0)]
    inv=np.zeros((P,P+1,2,2))
    ids=np.arange(P)
    for k in range(4,P+1):
        inv[:,k]=np.linalg.inv(G[ids+k]-G[ids])
    return inv


INV=gram()


@njit(cache=True)
def fit_curves(y,x,inv):
    n,m=y.shape
    curves=np.zeros((n,3,2))
    power=np.zeros(n)
    errors=np.zeros(n)
    arcs=np.zeros((n,3))
    coef=np.zeros((m,m+1,2))
    value=np.zeros((m,m+1))
    for r in range(n):
        base=0.
        for j in range(m):
            base+=y[r,j]**2
        for i in range(m):
            u=0.
            v=0.
            for s in range(m):
                j=(i+s)%m
                u+=x[j,0]*y[r,j]
                v+=x[j,1]*y[r,j]
                if s<3:
                    continue
                f=inv[i,s+1]
                a=f[0,0]*u+f[0,1]*v
                b=f[1,0]*u+f[1,1]*v
                value[i,s+1]=a*u+b*v
                coef[i,s+1,0]=a
                coef[i,s+1,1]=b
        best=-1.
        for i in range(m-8):
            for j in range(i+4,m-3):
                t=value[i,j-i]
                for k in range(j+4,min(m,i+m-3)):
                    score=t+value[j,k-j]+value[k,i+m-k]
                    if score>best:
                        best=score
                        a0=i
                        a1=j
                        a2=k
        for u in range(2):
            curves[r,0,u]=coef[a0,a1-a0,u]
            curves[r,1,u]=coef[a1,a2-a1,u]
            curves[r,2,u]=coef[a2,m+a0-a2,u]
        arcs[r,0]=a1-a0
        arcs[r,1]=a2-a1
        arcs[r,2]=m+a0-a2
        power[r]=max(0.,base-value[0,m])
        errors[r]=max(0.,base-best)
    return curves,power,errors,arcs


def prices(y):
    shape=y.shape[:-1]
    beta,power,loss,lens=fit_curves(np.ascontiguousarray(y.reshape(-1,P),dtype=float),X,INV)
    return beta.reshape(*shape,3,2),np.sqrt(power.reshape(shape)/P),np.sqrt(
        loss.reshape(shape)/P),lens.min(-1).reshape(shape)


def directions(y):
    """Antipodal completion for antisymmetric comparisons.
    Record a failure if the count of visible switches differs from three.
    """
    shape=y.shape[:-1]
    t=y.reshape(-1,P)
    u=np.concatenate((t[:,1:],-t[:,:1]),1)
    cross=(u>0.)!=(t>0.)
    # Center the two neighboring normalized directions before rotation.
    unit=RING/np.linalg.norm(RING,axis=-1,keepdims=True)
    inc=np.concatenate((unit[1:],-unit[:1]),0)-unit
    inc=inc/np.linalg.norm(inc,axis=-1,keepdims=True)
    keep=cross.sum(1)
    which=np.argsort(~cross,axis=1,kind='stable')[:,:3]
    signs=np.take_along_axis(np.sign(u-t),which,axis=1)
    coords=inc[which]*signs[...,None]
    return coords.reshape(*shape,3,3),keep.reshape(shape)


def recover(y,v):
    # Input model bids for all probes. The true profiles enter here
    # only to evaluate coefficients and forecasts (oracle permutation for
    # diagnostic set distance, no permutation for the voting change).
    ring=y[...,S['ring']]
    hats,one,three,small=prices(ring)
    angles,n=directions(ring)
    u=v[:,None]
    centered=u-u.mean(-1,keepdims=True)
    g=u[...,:2]-u[...,2:3]
    unit=centered/np.maximum(1.e-10,np.linalg.norm(centered,axis=-1,keepdims=True))
    score=angles@unit.swapaxes(-1,-2)
    worst=np.max(np.stack([np.min(score[...,np.arange(3),p],axis=-1)
                           for p in PERM]),axis=0)
    # Each recovered row is measured up to a separate additive constant.
    # Price distance is max error per unit of moved mass, i.e. range.
    shat=np.concatenate([hats,hats[...,:1]*0],-1)
    err=np.min(np.stack([np.ptp(shat[...,p,:]-u,axis=-1).max(-1) for p in PERM]),axis=0)
    xx=(A-B)[S['test'],:2]
    true=xx@g.swapaxes(-1,-2)
    new=xx@hats.swapaxes(-1,-2)
    avg=true.mean(-1)
    all_ok=true.min(-1)
    value=y[...,S['test']]
    ols=ring@np.linalg.pinv(X).T
    estimate=ols@xx.T
    def distance(a,b):
        return abs(a-b).mean(-1)
    # A flexible model can always find a spurious third line. Use held-out
    # error and the one-line residual as diagnostics.
    mid=np.median(new,axis=-1)
    return dict(visible=(n==3),switches=n,free_recover=((n==3)&(worst>=np.cos(np.pi/36))),
        residual=one,arcs=small,price_fit=three,price_set=err,price_recover=(err<.025),
        self_check=distance(mid,value),truth_check=distance(mid,np.median(true,axis=-1)),
        new_mean=distance(new.mean(-1),avg),raw_mean=distance(value,avg),
        direct_mean=distance(estimate,avg),new_min=distance(new.min(-1),all_ok),
        raw_min=distance(value,all_ok),direct_min=distance(estimate,all_ok),
        new_vote=(np.sign(new.min(-1))!=np.sign(all_ok)).mean(-1),
        raw_vote=(np.sign(value)!=np.sign(all_ok)).mean(-1))
