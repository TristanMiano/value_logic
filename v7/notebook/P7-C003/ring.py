"""Three residents, independent solution in the supplier's basis.
P7-C003, Codex (GPT-6)."""
from decimal import Decimal as D,localcontext
from pathlib import Path
import sys
import numpy as np
from numba import njit
from measure import table
from adopt import best

A=(1.25,1.5,1.6,1.65,1.8,2.5)
H=512
R=.45
C=.25
EPS=(0.,1.e-14,1.e-8,.001)


@njit
def turn(x,y,a,m):
    x0,x1=x
    y0,y1=y
    d=np.sqrt(x0*x0+x1*x1)
    e0,e1=(x0/d,x1/d) if d>0 else (1.,0.)
    u=a*(e0*y0+e1*y1)
    v=a*(e0*y1-e1*y0)
    b=m*d*d
    if (u/(1.+b))**2+v*v>R**2:
        lower=1.
        upper=a
        for j in range(52):
            p=(lower+upper)/2.
            if (u/(p+b))**2+(v/p)**2<=R**2:
                upper=p
            else:
                lower=p
        u/=upper+b
        v/=upper
    else:
        u/=1.+b
    return np.array([u*e0-v*e1,u*e1+v*e0])


@njit
def chain(z,a,orders,h):
    m=a/C
    T=len(orders)
    path=np.zeros((T+1,3,2))
    path[0]=z
    for j in range(T):
        p=path[j+1]
        p[:]=path[j]
        orig=path[j] if h<1. else p
        for i in orders[j]:
            x=orig[(i+2)%3]
            y=orig[(i+1)%3]
            q=turn(x,y,a,m)
            p[i]=orig[i]+h*(q-orig[i])
    return path


def check():
    rng=np.random.default_rng(5816742)
    for a in A:
        m=a/C
        L=np.roll(np.eye(3),1,axis=1)*2*m
        for j in range(800):
            b=rng.standard_normal((3,2))
            b*=R*rng.random((3,1))**.5/np.linalg.norm(b,axis=1,keepdims=True)
            q=turn(b[2],b[1],a,m)
            alt=np.pad(b,((0,0),(0,1)))
            best(alt,L*C,L,0,False)
            assert np.linalg.norm(alt[0,:2]-q)<1.e-9


def rigorous(digits,exponent):
    # High-precision arithmetic for first escape, before any large turn.
    with localcontext() as ctx:
        ctx.prec=digits
        a=D('2.5')
        m=D(10)
        r=D('.15').sqrt()
        x=(r,D(0))
        y=(r,D(10)**exponent)
        for n in range(500):
            dot=x[0]*y[0]+x[1]*y[1]
            square=x[0]*x[0]+x[1]*x[1]
            if abs(x[0]-y[0])+abs(x[1]-y[1])>D('.02'):
                return n
            q=tuple(a*(yi-m*dot*xi/(1+m*square)) for xi,yi in zip(x,y))
            assert sum(v*v for v in q)<D('.45')**2
            x,y=q,x
        raise ArithmeticError()


def high(work):
    rows=[]
    for e in [-3,-8,-14,-30,-60,-100]:
        t=rigorous(180,e)
        assert t==rigorous(250,e)
        rows.append(dict(exponent=e,turn=t,linear=np.log(.02/10.**e)/np.log(2.5)))
    table(work,'ring_decimal',rows)


def outcomes(path,a):
    value=path[...,:]
    dot=(value*np.roll(value,-1,axis=-2)).sum(axis=-1)
    sq=(value**2).sum(axis=-1)
    gain=a*dot-.5*sq-.5*(a/C)*np.roll(dot,1,axis=-1)**2
    assert (gain[:,0]>0).all() and sq.max()<R**2+1.e-12
    dist=np.sqrt(((value-np.roll(value,-1,axis=-2))**2).sum(axis=-1)).max(axis=-1)
    layer=value[:,-64:]
    late=sq[:,-64:]
    cycle=np.linalg.norm(layer[:,2:]-layer[:,:-2],axis=-1).max(axis=(1,2))
    difference=np.linalg.norm(layer[:,1:]-layer[:,:-1],axis=-1).mean(axis=(1,2))
    cap=late.min(axis=(1,2))>R**2-1.e-8
    alternates=(cycle<1.e-7)&cap&(difference>.60)
    lost=dist>.02
    return dict(n=len(path),ever=lost.any(axis=1).mean(),
        first=np.argmax(lost,axis=1).mean() if lost.any(axis=1).all() else np.nan,
        close=(dist[:,-64:].max(1)<.001).mean(),
        cycle=alternates.mean(),travel=difference.mean(),private=late.mean()/2,
        gain=gain[:,-64:].mean(),loss=(gain[:,-64:]< -1.e-8).mean())


def run(work):
    check()
    high(work)
    rows=[]
    orders=np.random.default_rng(5320266).random((128,H,3)).argsort(axis=-1)
    f=np.tile(np.arange(3),(1,H,1))
    for a in A:
        r=np.sqrt((a-1)*C/a)
        for mode,order,h in [('forward',f,1.),('back',f[:,:,[0,2,1]],1.),
                             ('partial',f,.1),('random',orders,1.)]:
            for eps in EPS:
                for index,way in [(1,'angle'),(0,'radial')]:
                    if eps==0 and index==0:
                        continue
                    z=np.array([[r,0.]]*3)
                    z[1,index]+=eps
                    p=np.stack([chain(z,a,u,h) for u in order])
                    out=outcomes(p,a)
                    if mode=='forward' and eps>0 and index==1:
                        assert out['cycle']==1.
                    rows.append(dict(a=a,order=mode,eps=eps,way=way,**out))
    table(work,'ring',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
