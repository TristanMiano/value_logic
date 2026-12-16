"""What else changed when a learned representation predicted a different future?"""
from pathlib import Path
import sys
import numpy as np
from transfer7 import (trials,run,ETA,P,N,COUNT,BATCH,COST,OFF,WIDTHS,
                        premium,save,location,Y)

MODES=("shared","head","whole","output","reset","slow","nom","native")
PROBES={"one":"FSSSSSSS", "two":"FFSSSSSS", "spaced":"FSSSFSSS",
        "four":"FSSSSFSSSSFSSSSFSSSS"}


def step(m,mode,idx):
    lib=m.lib
    i=lib.arange(COUNT)
    x=m.pred()[i,idx]
    y=m.label[i,idx]
    if mode=="whole":
        grads=lib.autograd.grad(x.sum(),m.parameters)
        norm=sum(g.flatten(start_dim=1).square().sum(1) for g in grads)
        gain=ETA*(y-x).detach()/norm
        with lib.no_grad():
            for a,g in zip(m.parameters,grads):
                a.add_(g*gain.reshape((-1,)+(1,)*(a.ndim-1)))
        return
    opt=m.optimizer
    opt.zero_grad()
    (x-y).square().sum().backward()
    if mode=="nom":
        for d in opt.state.values():d["exp_avg"].zero_()
    if mode=="output":
        for a in m.parameters[:-2]:a.grad=None
    opt.step()


def freeze(m,state,mode):
    m.reset(state)
    if mode=="slow":m.optimizer.param_groups[0]["lr"]=.001
    if mode=="reset":m.optimizer=m.lib.optim.Adam(m.parameters,lr=.01)


def events(m,state,mode,z):
    freeze(m,state,mode)
    first=[]
    for _ in range(2):
        first.append(m.pred().detach().numpy().copy())
        if len(first)==1:step(m,mode,m.lib.full((COUNT,),2))
    freeze(m,state,mode)
    a=[]
    for j in range(len(z)+1):
        v=m.pred().detach().numpy().astype(float)
        a.append(premium(v,P)>COST)
        if j==len(z):break
        idx=m.lib.tensor(a[-1].astype(int)*2+z[j],dtype=m.lib.long)
        if mode=="native":
            # Preserve the original reduction order even when using a single example.
            m.update((BATCH*m.lib.eye(4))[idx])
        else:step(m,mode,idx)
    return np.array(a),v,first[-1]


def probes(m,state):
    data={}
    for key,pattern in PROBES.items():
        m.reset(state)
        d=[]
        for stage in pattern:
            m.update((BATCH*m.lib.eye(4))[2+(stage=="S")].repeat(COUNT,1))
            d.append(premium(m.pred().detach().numpy().astype(float),P))
        data["q_"+key]=np.stack(d,axis=1)
    return data


def path(work,w,offset):
    return work/"ends"/f"move_{w}_{offset}.npz"


def fit(work,w,offset):
    m,raw,k,h,z=trials(offset,w)
    state=m.state()
    d=probes(m,state)
    lengths=np.sqrt((h**2).sum(2)+1)
    with np.load(location(work,w,offset)) as ref:
        np.testing.assert_array_equal(ref["raw"],raw)
        for mode in MODES:
            if mode in ("shared","head"):
                gram=k if mode=="shared" else k*lengths[:,None,:]/lengths[:,:,None]
                a,v=run(raw,gram,z)
                first=raw-ETA*raw[:,2,None]*gram[:,2]
            else:a,v,first=events(m,state,mode,z)
            assert a.shape==(513,COUNT) and np.isfinite(v).all()
            if mode=="native":np.testing.assert_array_equal(a.T,ref["native_base"])
            d[mode]=a.T
            d["last_"+mode]=v
            d["first_"+mode]=first
    np.savez_compressed(path(work,w,offset),**d)


if __name__=="__main__":
    fit(Path(sys.argv[1]),*map(int,sys.argv[2:]))
