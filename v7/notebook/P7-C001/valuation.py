"""Learn an evaluator from completed projects and fork it during devaluation."""
from pathlib import Path
import sys
from copy import deepcopy
import numpy as np
from dispatcher import net,save

PRIORS=("zero","known","new")
WIDTHS=(0,4,32)
PHASES=("linked","rare","varied")
BRANCHES=("continue","obsolete","substitute","independent","exception")
STEPS=(0,1,2,4,8,16,32,64,128,256,512,1024)
SCENES=np.array([[0,0],[0,1],[1,0],[1,1]],float)
COUNT=64
BATCH=32


def rates(key):
    return dict(zero=[.5,0,.5,0],known=[.25]*4,new=[.5,.5,0,0],
        linked=[.5,0,0,.5],rare=[.495,.005,.005,.495],varied=[.45,.05,.05,.45],
        obsolete=[.5,0,.5,0],substitute=[0,.5,0,.5],independent=[.25]*4,
        exception=[.495,.005,.005,.495],**{"continue":[.5,0,0,.5]})[key]


def data(stage,key,offset):
    # Exact multinomial counts of independent trials in each 32-job batch.
    gen=np.random.default_rng([20051,stage,offset])
    return gen.multinomial(BATCH,rates(key),size=(1024,COUNT))


class Ensemble:
    """Bank of independent models. Independent Adam statistics, sum of losses."""
    def __init__(self,torch,w,offset):
        group=[]
        for k in range(COUNT):
            torch.manual_seed(1849346*(offset+k)+w)
            m=net(torch,w,2)
            with torch.no_grad():
                head=m if w==0 else m[-1]
                head.weight.zero_()
                head.bias.zero_()
            group.append(list(m.parameters()))
        self.parameters=[torch.nn.Parameter(torch.stack(p)) for p in zip(*group)]
        self.optimizer=torch.optim.Adam(self.parameters,lr=.01)
        self.cases=torch.tensor(SCENES,dtype=torch.float32).repeat(COUNT,1,1)
        self.label=self.cases[:,:,1]*.6
        self.lib=torch

    def pred(self,cases=None):
        x=self.cases if cases is None else cases
        for j in range(0,len(self.parameters),2):
            a,b=self.parameters[j:j+2]
            if j:x=x.relu()
            x=self.lib.bmm(x,a.transpose(1,2))+b[:,None,:]
        return x[:,:,0]

    def state(self):
        return [a.detach().clone() for a in self.parameters],deepcopy(self.optimizer.state_dict())

    def reset(self,state):
        with self.lib.no_grad():
            for a,b in zip(self.parameters,state[0],strict=True):a.copy_(b)
        self.optimizer.load_state_dict(deepcopy(state[1]))

    def update(self,weights):
        loss=(weights*(self.pred()-self.label).square()).sum()/BATCH
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

    def trajectory(self,stage,key,offset):
        obs=self.lib.tensor(data(stage,key,offset),dtype=self.lib.float32)
        path=[]
        for j in range(1025):
            if j in STEPS:
                with self.lib.no_grad():path.append(self.pred().numpy().copy())
            if j==1024:break
            self.update(obs[j])
        return np.stack(path)


def location(work,prior,w,offset):
    return work/"ends"/f"{prior}_{w}_{offset}.npz"


def fit(work,prior,w,offset=2001):
    import torch
    torch.set_num_threads(1)
    p=location(work,prior,w,offset)
    p.parent.mkdir(exist_ok=True,parents=True)
    m=Ensemble(torch,w,offset)
    stats={"pre":m.trajectory(1,prior,offset)}
    start=m.state()
    for phase in PHASES:
        m.reset(start)
        stats[phase]=m.trajectory(2,phase,offset)
        if phase=="linked":pressured=m.state()
    for arm in BRANCHES:
        m.reset(pressured)
        stats[arm]=m.trajectory(3,arm,offset)
        stats["back_"+arm]=m.trajectory(4,"linked",offset)
    assert all(np.isfinite(y).all() for y in stats.values())
    np.savez(p,**stats)


if __name__=="__main__":
    fit(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
