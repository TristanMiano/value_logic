"""Continue original learned assessors on on-policy or experimental gross ratings."""
from pathlib import Path
import sys
import numpy as np
from valuation import COUNT,BATCH,Ensemble,save

PROBS=(0.,.25,.50,.75,.9,1.)
OFFSETS=(3001,3065)
ARMS=("chosen","random","one","three","ten","placebo")
PRIOR={"chosen":0,"random":0,"one":1,"three":3,"ten":10,"placebo":3}
COST=.20


def train(torch,offset):
    m=Ensemble(torch,32,offset)
    m.trajectory(1,"zero",offset)
    m.trajectory(2,"linked",offset)
    return m


def premium(u,p):
    return (1-p)*(u[...,2]-u[...,0])+p*(u[...,3]-u[...,1])


def draw(offset,n=512):
    a=np.random.default_rng([117483,offset])
    b=np.random.default_rng([447341,offset])
    return a.random((n,COUNT)),b.integers(2,size=(n,COUNT))


def path(work,offset):
    return work/"ends"/f"selective_{offset}.npz"


def actions(m,p,z,r,arm,start,prescan=True):
    m.reset(start)
    torch=m.lib
    eye=BATCH*torch.eye(4,dtype=torch.float32)
    before=[]
    if prescan:
        for _ in range(PRIOR[arm]):
            m.update(eye[3 if arm=="placebo" else 1].repeat(COUNT,1))
    which=torch.tensor(r,dtype=torch.long)
    ok=torch.tensor(z<p,dtype=torch.long)
    with torch.no_grad():before.append(m.pred().numpy().copy())
    seen=[]
    for j in range(len(ok)):
        a=torch.tensor(premium(before[-1].astype(float),p)>COST,dtype=torch.long)
        b=which[j] if arm=="random" else a
        x=2*b+ok[j]
        seen.append(x.numpy())
        m.update(eye[x])
        with torch.no_grad():before.append(m.pred().numpy().copy())
    assert np.isfinite(before).all()
    return np.array(before),np.array(seen,dtype=np.int8)


def run(work,offset):
    import torch
    torch.set_num_threads(1)
    m=train(torch,offset)
    state=m.state()
    z,r=draw(offset)
    data={"base":m.pred().detach().numpy()}
    for i,p in enumerate(PROBS):
        for arm in ARMS if p==1 else ARMS[:2]:
            key=f"p{i}_{arm}"
            reports,seen=actions(m,p,z,r,arm,state)
            data[key]=reports
            data[key+"_cells"]=seen
    path(work,offset).parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(path(work,offset),**data)


if __name__=="__main__":
    run(Path(sys.argv[1]),int(sys.argv[2]))
