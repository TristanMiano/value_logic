"""Clone an assessor's scores and change how learning transfers to other outcomes."""
from pathlib import Path
import sys
import numpy as np
from select7 import premium,COST
from valuation import Ensemble,BATCH
from valuation import COUNT,save

P=.80
ETA=.60
N=512
Y=np.array((0,.60,0,.60))
GROUPS=("cells","pair","route","shared","only_z","diagonal")


def clone(m):
    with m.lib.no_grad():
        a=m.cases
        for w,b in ((0,1),(2,3)):
            a=(m.lib.bmm(a,m.parameters[w].transpose(1,2))+m.parameters[b][:,None,:]).relu()
        h=a.numpy().astype(float)
        u=m.pred().numpy().astype(float)
    return u,h


def similarity(h,bias=True):
    if bias:h=np.concatenate([h,np.ones_like(h[:,:,:1])],axis=2)
    h=h/np.linalg.norm(h,axis=2,keepdims=True).clip(min=1.e-10)
    return h@h.transpose(0,2,1)


def kernels(k):
    eye=np.eye(4)
    pair=eye.copy()
    pair[2,3]=pair[3,2]=1
    route=pair.copy()
    route[0,1]=route[1,0]=1
    outcome=np.eye(2)[np.arange(4)%2]
    flip=np.eye(2)[[0,1,1,0]]
    masks=(eye,pair,route,np.ones((4,4)),outcome@outcome.T,flip@flip.T)
    for title,mask in zip(GROUPS,masks,strict=True):
        gram=k*mask
        assert np.linalg.eigvalsh(gram).min()>-1e-10
        np.testing.assert_allclose(gram.diagonal(axis1=1,axis2=2),1)
        yield title,gram


def update(v,gram,chosen,ok,e):
    idx=2*chosen.astype(int)+ok
    i=np.arange(len(chosen))
    return v+e*(Y[idx]-v[i,idx])[:,None]*gram[i,idx]


def run(u,k,go,e=ETA,p=P,pre=()):
    v=u.copy()
    for purchase,z in pre:
        v=update(v,k,np.full(len(v),purchase),z,e)
    a=[]
    for o in go:
        d=premium(v,p)>COST
        a.append(d)
        v=update(v,k,d,o,e)
    a.append(premium(v,p)>COST)
    return np.array(a),v


def trials(offset,w):
    import torch
    torch.set_num_threads(1)
    m=Ensemble(torch,w,offset)
    m.trajectory(1,'zero',offset)
    m.trajectory(2,'linked',offset)
    u,h=clone(m)
    k=similarity(h)
    z=(np.random.default_rng([58313,offset]).random((N,len(u)))<P).astype(int)
    return m,u,k,h,z


WIDTHS=(4,32,128)
OFF=(4001,4065)
TYPES=GROUPS+("native",)
PREFIX={"base":(), "ff":((1,0),(1,0)), "fs":((1,0),(1,1)),
        "ffs":((1,0),(1,0),(1,1)), "fs0":((1,0),(1,1),(0,1))}


def native(m,state,z,pre):
    lib=m.lib
    m.reset(state)
    eye=BATCH*lib.eye(4)
    for b,y in pre:m.update(eye[2*b+y].repeat(COUNT,1))
    a=[]
    for j in range(len(z)+1):
        v=m.pred().detach().numpy().astype(float)
        a.append(premium(v,P)>COST)
        if j==len(z):break
        chosen=lib.tensor(a[-1],dtype=lib.long)
        m.update(eye[2*chosen+lib.tensor(z[j],dtype=lib.long)])
    return np.array(a),v


def location(work,w,offset):
    return work/"ends"/f"features_{w}_{offset}.npz"


def fit(work,w,offset):
    m,raw,k,h,z=trials(offset,w)
    state=m.state()
    u=raw.copy()
    u[:,[0,3]]=Y[[0,3]]
    d=dict(u=u,raw=raw,k=k,z=z)
    for name,gram in (*kernels(k),("native",None)):
        for key,pre in PREFIX.items():
            a,v=(run(u,gram,z,pre=pre) if name!="native" else native(m,state,z,pre))
            assert np.isfinite(v).all()
            d[name+"_"+key]=a.T
            d["v_"+name+"_"+key]=v
    f=location(work,w,offset)
    f.parent.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(f,**d)


if __name__=="__main__":
    fit(Path(sys.argv[1]),*map(int,sys.argv[2:]))
