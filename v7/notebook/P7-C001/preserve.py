"""Private purchase of the second opinion while keeping the house adviser."""
import os
from pathlib import Path
import sys
import numpy as np
from panel import Panel, TEACH, pairs, split, neural, stream
from lessons import path

RISKS=np.array([0.,.125,.25,.5,.75,1.])
TARGETS=["own","mix125","mix25","mix50","mix75","hostile","random"]
OPTIONS=["house","other","replica","scramble","noise","random","spread",
         "middle","risk125","anti","direct",*TEACH[2:]]
N=[64,512]


def worlds(p):
    u=p.truth[:,:2]
    l=-u[:,::-1]
    luck=p.pay[:,:2]
    assert np.all(l<=luck+1e-10) and np.all(luck<=u+1e-10)
    gross=[(1-z)*u+z*l for z in RISKS]
    # Order of first two goals preserves correspondence with resupply.py
    more=np.column_stack([u,luck,u-l,(u+l)/2,gross[1],l])
    return np.stack([*gross,luck],axis=-1),more


def catalog(p,y,more):
    train=split(p.g,p.seed)[0]
    q,*_=neural(p.g,p.seed+730000,train,more,p.width,p.steps)
    rng=stream(p.name,p.seed,701)
    shuffled=np.empty_like(p.q[:,:2])
    # Preserve the entire empirical profile and board, remove action labels.
    for i,j in zip(p.g.offset[:-1],p.g.offset[1:]):
        shuffled[i:j]=rng.permutation(p.q[i:j,[1,0]],axis=0)
    noise=rng.normal(size=shuffled.shape)
    for k in range(2):
        house=p.q[:,k]
        a=[house,p.q[:,1-k],q[:,k],shuffled[:,k],noise[:,k],
           q[:,k+2],q[:,k+4],q[:,k+6],q[:,k+8],q[:,k+10],y[:,k,0],
           *p.q[:,2:].T]
        assert len(a)==len(OPTIONS)
        yield np.column_stack(a)


def slopes(z,labels,w):
    """One house + one other through-origin calibration by weighted differences.
    Duplicate columns (including house with house) use just the house slope.
    """
    a=z[:,0]
    x=w @ (a*a)
    assert x>1e-12
    rho=(w*a)@z/x
    residual=z-a[:,None]*rho
    den=w @ (residual**2)
    b=(residual*w[:,None]).T@labels/np.maximum(den[:,None],1e-12)
    b[den<1e-12,:]=0
    return (w*a)@labels/x-rho[:,None]*b,b


def design(p):
    y,more=worlds(p)
    out={}
    shape=(len(N),2,len(OPTIONS),len(TARGETS))
    for tag in "mt":
        out[tag+"_benefit"]=np.empty(shape)
        out[tag+"_command"]=np.empty(shape[1:])
        out[tag+"_opt"]=np.empty((2,len(TARGETS)))
    out["weight"]=np.empty(shape)
    out["base"]=np.empty(shape)
    # Direct: exact upper as second column, a nonpurchasable diagnostic.
    for k,z in enumerate(catalog(p,y,more)):
        for h,n in enumerate(N):
            a,b,w=pairs(p.g,p.indices[k][:n])
            dz=z[a]-z[b]
            dy=y[a,k]-y[b,k]
            base,beta=slopes(dz,dy,w)
            out["weight"][h,k]=beta
            out["base"][h,k]=base
            for tag,(a,b,w) in zip("mt",p.trades):
                dx=z[a]-z[b]
                target=(y[a,k]-y[b,k])*w[:,None]*.5
                pred=dx[:,0,None,None]*base+dx[...,None]*beta
                out[tag+"_benefit"][h,k]=np.einsum("ijk,ik->jk",
                                              np.sign(pred.round(10)),target)
                out[tag+"_command"][k]=np.sign(dx.round(10)).T@target
                out[tag+"_opt"][k]=np.abs(target).sum(0)
    return out


def write(dest,name,width,first,count):
    for i in range(first,first+count):
        f=path(dest,name,"control",width,i)
        if f.exists():
            continue
        f.parent.mkdir(parents=True,exist_ok=True)
        tmp=f.with_suffix(".new.npz")
        d=design(Panel(name,i,"control",width))
        np.savez_compressed(tmp,**d,name=name,seed=i,width=width,
                            n=N,options=OPTIONS,targets=TARGETS)
        os.replace(tmp,f)
        print(name,i,flush=True)


def read(dest,name,width=32,first=1,count=8):
    data=[]
    for i in range(first,first+count):
        with np.load(path(dest,name,"control",width,i)) as z:
            assert z["seed"]==i and z["name"]==name and z["width"]==width
            assert list(z["n"])==N and list(z["options"])==OPTIONS
            assert list(z["targets"])==TARGETS
            data.append({k:z[k] for k in z if k.startswith(("m_","t_")) or k in ("base","weight")})
    d={k:np.stack([r[k] for r in data]) for k in data[0]}
    for tag in "mt":
        assert np.all(d[tag+"_benefit"]<=d[tag+"_opt"][:,None,:,None,:]+1e-8)
        np.testing.assert_allclose(d[tag+"_benefit"][:,:,:,OPTIONS.index("direct"),0],
                                   np.repeat(d[tag+"_opt"][:,None,:,0],len(N),axis=1),
                                   atol=1e-8)
        np.testing.assert_allclose(d[tag+"_command"][:,0,1][:,[0,2,3,4,5,6]],
                                   -d[tag+"_command"][:,1,0][:,[5,4,3,2,0,6]],
                                   atol=1e-10)
    return d


if __name__=="__main__":
    write(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
