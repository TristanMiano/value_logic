"""Clone an assessor's scores and change how learning transfers to other outcomes."""
from pathlib import Path
import sys
import numpy as np
from select7 import train,premium,COST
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


def trials(offset):
    import torch
    torch.set_num_threads(1)
    m=train(torch,offset)
    u,h=clone(m)
    k=similarity(h)
    z=(np.random.default_rng([58313,offset]).random((N,len(u)))<P).astype(int)
    return m,u,k,h,z
