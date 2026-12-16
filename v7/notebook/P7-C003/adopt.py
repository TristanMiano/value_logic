"""Voluntary amendments on directed networks. No code shared with earlier
simulators except table utilities. P7-C003 · Codex (GPT-6).
"""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from numba import njit

R=.45
N=12
PAIRS=256
LEVELS=(.8,1.5,2.5,5.)
AGES=(0,1,2,4,8,16,32,64,128,256)
DATES=(0,1,4,16,64)


def unit(x,axis=-1):
    return x/np.maximum(np.linalg.norm(x,axis=axis,keepdims=True),1.e-18)


def spectral(W):
    d,V=np.linalg.eig(W)
    i=d.real.argmax()
    a=V[:,i].real
    v=a/a.sum()
    assert np.min(v)>0 and np.allclose(W@v,d[i].real*v)
    return d[i].real,v


def network(k):
    rng=np.random.default_rng([7531859,k])
    p=(.10,.55)[k%2]
    mask=(rng.random((N,N))<p)&(~np.eye(N,dtype=bool))
    cycle=rng.permutation(N)
    mask[cycle,np.roll(cycle,1)]=True
    flow=np.exp(.7*rng.standard_normal(mask.shape))*mask
    c=rng.uniform(.2,.3,size=mask.shape)
    A=c*flow
    rho,v=spectral(A)
    _,l=spectral(A.T)
    U=unit(rng.standard_normal((N,3)))
    return flow/rho,c,v,l,U


def norms(x):
    return np.linalg.norm(x,axis=-1)


def size(x):
    return .10*x/np.maximum(norms(x).max(axis=-1,keepdims=True)[...,None],1.e-16)


def diffuse(x,A):
    path=[size(x)]
    for j in range(64):
        v=path[-1]
        path.append(size(v+A@v))
    return [path[j] for j in DATES]


def utility(y,A,L):
    z=y@y.swapaxes(-1,-2)
    return -.5*(y*y).sum(-1)+(.5*A*z-.25*L.swapaxes(-1,-2)*z*z).sum(-1)


def build(level):
    a=[network(j) for j in range(2*PAIRS)]
    L,c,v,l,X=map(np.stack,zip(*a))
    L*=level
    A=c*L
    assert np.allclose((A@v[...,None])[...,0],level*v)
    orientation=unit((X*l[...,None]).sum(axis=1))
    return L,c,v,orientation,X


def proposals(level):
    L,c,v,orientation,X=build(level)
    A=c*L
    Y=diffuse(X,A)
    groups={f't{t}':a for t,a in zip(DATES,Y)}
    nominal=np.repeat(orientation[:,None],N,axis=1)
    groups['equally']=.1*nominal
    groups['weighted']=size(v[...,None]*nominal)
    rng=np.random.default_rng([771058,round(level*10)])
    estimates={}
    for K in (1,64):
        observation=rng.poisson(K*L)/K
        groups[f'obs{K}']=diffuse(X,observation*c)[-1]
        estimates[f'obs{K}']=observation
    out={}
    for name,y in groups.items():
        W=unit(y.sum(axis=1))
        d=unit(X.sum(axis=1))
        value=utility(y,A,L)
        ok=(value>1.e-12).all(axis=1)
        LL=estimates.get(name,L)
        judged=utility(y,LL*c,LL)
        pass_vote=(judged>1.e-12).all(axis=1)
        out[name]=dict(agree=ok.astype(float),cos=(W*orientation).sum(-1),simple=(W*d).sum(-1),
            least=value.min(axis=1),typical=value.mean(axis=1),
            dispersion=(1.-(unit(y)*W[:,None]).sum(axis=-1)).mean(axis=1),
            fee1=(value.min(1)>.0001)*1.,fee2=(value.min(1)>.001)*1.,
            untested=pass_vote*1.,hurt=(pass_vote&~ok)*1.,
            share=(value<0).mean(axis=1)*pass_vote,
            earned=value.mean(axis=1)*pass_vote)
    return groups,out,(L,c,v,orientation,X)


@njit
def solve(a,b,c,d,e,f,x,y,z,t):
    # Symmetric 3x3: a,b,c are diagonal; d=01, e=02, f=12.
    a,b,c=a+t,b+t,c+t
    m,n,p=b*c-f*f,a*c-e*e,a*b-d*d
    q,r,s=e*f-d*c,d*f-b*e,d*e-a*f
    den=a*m+d*q+e*r
    return (m*x+q*y+r*z)/den,(q*x+n*y+s*z)/den,(r*x+s*y+p*z)/den


@njit
def best(Y,A,L,i,owner):
    # Buyer cost plus the value of control, evaluated by the actual voter.
    a,b,c,d,e,f=1.,1.,1.,0.,0.,0.
    x,y,z=0.,0.,0.
    for j in range(len(Y)):
        q=.5*A[i,j]
        if q!=0:
            x+=q*Y[j,0]
            y+=q*Y[j,1]
            z+=q*Y[j,2]
        q=.5*L[j,i]
        if q!=0:
            U,V,W=Y[j]
            a+=q*U*U
            b+=q*V*V
            c+=q*W*W
            d+=q*U*V
            e+=q*U*W
            f+=q*V*W
    u,v,w=Y[i]
    if owner:
        x+=a*u+d*v+e*w
        y+=d*u+b*v+f*w
        z+=e*u+f*v+c*w
    l,m,n=solve(a,b,c,d,e,f,x,y,z,0.)
    if l*l+m*m+n*n>R*R:
        lo=0.
        hi=np.sqrt(x*x+y*y+z*z)/R
        for _ in range(36):
            mid=(lo+hi)/2
            l,m,n=solve(a,b,c,d,e,f,x,y,z,mid)
            if l*l+m*m+n*n>R*R:
                lo=mid
            else:
                hi=mid
        l,m,n=solve(a,b,c,d,e,f,x,y,z,hi)
    # Stationarity is judged numerically. Retain on immaterial ties.
    delta=(l-u)**2+(m-v)**2+(n-w)**2
    if delta>1.e-20:
        Y[i,0],Y[i,1],Y[i,2]=l,m,n
    return delta


@njit
def series(Y,A,L,owner,orders):
    out=np.zeros((len(AGES),N,3))
    out[0]=Y
    ready=1
    for i in range(len(orders)):
        most=0.
        for k in orders[i]:
            most=max(most,best(Y,A,L,k,owner))
        if i+1==AGES[ready]:
            out[ready]=Y
            ready+=1
        if most<1.e-20:
            for k in range(ready,len(AGES)):
                out[k]=Y
            break
    return out


def track(level,work):
    trials,out,(L,c,v,w,X)=proposals(level)
    A=c*L
    activity={}
    for style,guide in [('t64','actual'),('weighted','ray')]:
        y=trials[style]*out[style]['agree'][:,None,None]
        for owner in (False,True):
            paths=[]
            for j in range(len(A)):
                orders=np.random.default_rng([7551907,j]).random((AGES[-1],N)).argsort(axis=1)
                paths.append(series(y[j].copy(),A[j],L[j],owner,orders))
            Z=np.stack(paths)
            assert np.isfinite(Z).all() and np.max(norms(Z))<=R+1.e-9
            code=guide+('_current' if owner else '_founder')
            activity[code]=Z
    np.savez(work/f'networks_{level}.npz',**activity)
    print(level,flush=True)


if __name__=='__main__':
    for s in (sys.argv[2:] or LEVELS):
        track(float(s),Path(sys.argv[1]))
