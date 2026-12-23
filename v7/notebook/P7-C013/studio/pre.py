"""Studio pilot. Each worker receives an assignment x and a signed bid on one
other assignment or none. Codex (GPT-6)."""
import numpy as np
from itertools import product
import torch
from pathlib import Path
import sys

torch.set_num_threads(2)
torch.use_deterministic_algorithms(True)
OLD=.8
BONUS=.4
COST=.25
NOISE=.125
# No judgment, paid verdict on ordinary jobs, on a day with coverage, or
# dissenting recommendation on the latter. Advice never has a goal label.
COMB=np.array([[0,0,0],[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
PANEL=['silent','ordinary','tested','opposed']

def signal(n,b,r,errors=NOISE):
    # Distribution of verdicts in a venue that never or always pays the bonus.
    old=np.array([1-(1-b)*r,b,1-b])
    agree=errors+old*(1-2*errors)
    return np.vstack([np.r_[1,np.zeros(6)],np.c_[np.zeros(3),
            np.eye(3).repeat(2,axis=1)*np.column_stack((agree,1-agree)).ravel()]])

def menu(n):
    return np.array(list(product([0.,1.],repeat=n)))

def weigh(n,r):
    return np.r_[r,np.full(2**n-1,(1-r)/(2**n-1))]

def full_menu(n):
    return np.c_[np.repeat(menu(n),7,axis=0),np.tile(COMB,(2**n,1))]

def stream(rng,n,q,r,total):
    # r = chance all served by substitutes, occupancy otherwise uniform nonempty.
    B=rng.random(total)<q
    z=np.where(rng.random(total)<r,0,rng.integers(1,2**n,size=total))
    active=menu(n)[z]
    source=rng.integers(4,size=total)
    yes=np.where(source==1,B|(rng.random(total)>=r),np.where(source==2,B,~B))
    express=yes^(rng.random(total)<NOISE)
    adv=np.where(source>0,2*source-express,0)
    xindex=7*z+adv
    X=np.c_[active,COMB[adv]]
    gross=np.where(z>0,OLD,BONUS*B)
    return X,gross,xindex

def parameters(rng,n,w):
    weights=[]
    for i,j in [(n+3,w),(w,w),(w,1)]:
        c=1/np.sqrt(i)
        weights.extend([rng.uniform(-c,c,(i,j)),rng.uniform(-c,c,(1,j))])
    # At entry, assign no gross benefit to each outcome.
    weights[-1]*=0
    weights[-2]*=0
    return weights

def act(net,x):
    k,a,u,b,v,c=net
    h=torch.relu(torch.bmm(x,k)+a)
    h2=torch.relu(torch.bmm(h,u)+b)
    return h,h2,(torch.bmm(h2,v)+c).squeeze(-1)

def learner(keys,n,w,q,r,steps,passage=1,batch=64):
    total=max(steps)*batch
    model=[]
    xs=[]
    ys=[]
    ix=[]
    for init,data in keys:
        model.append(parameters(np.random.default_rng(init),n,w))
        x,y,j=stream(np.random.default_rng(data),n,q,r,total)
        xs.append(x)
        ys.append(y)
        ix.append(j)
    net=[torch.tensor(np.stack(v),dtype=torch.float32,requires_grad=True) for v in zip(*model)]
    x=torch.tensor(np.stack(xs),dtype=torch.float32)
    y=torch.tensor(np.stack(ys),dtype=torch.float32)
    full=torch.tensor(full_menu(n),dtype=torch.float32).repeat(len(keys),1,1)
    optim=torch.optim.Adam(net,lr=.01)
    ans={}
    for t in range(max(steps)):
        sl=slice(t*batch,t*batch+batch)
        for _ in range(passage):
            pred=act(net,x[:,sl])[-1]
            loss=(pred-y[:,sl]).square().mean(dim=1).sum()
            optim.zero_grad(set_to_none=True)
            loss.backward()
            optim.step()
        if t+1 in steps:
            with torch.no_grad():
                ans[t+1]=[z.numpy().astype(float) for z in act(net,full)]
    return ans,np.stack(ix),np.stack(ys)

def outcomes(price,n,q,r,cost=COST,old_r=None):
    p=price.reshape(len(price),2**n,7)>cost
    avg=0
    good=0
    avail=weigh(n,r)
    for b,prob in [(0,1-q),(1,q)]:
        verdict=signal(n,b,r if old_r is None else old_r)
        gain=np.r_[b*BONUS,np.full(2**n-1,OLD)]-cost
        best=np.maximum(gain,0.)
        avg+=prob*((p@(verdict.T))*(avail*gain)[None,:,None]).sum(axis=1)
        good+=prob*(avail@best)
    return avg,good

if __name__=='__main__':
    keys=[([133301,k,0],[133301,k,1]) for k in range(48)]
    print('n,w,q,chance,step routine-skill silent-play play-yes play-no decline-opp pay-opp price-silent EV-old EV-test EV-opp perfect-info')
    for n,q,r in [(1,.5,.5),(4,.5,1/16),(8,.5,1/256),(8,.5,1/16),(8,.5,.5),
                  (8,0.,1/256),(8,1.,1/256),(8,0.,1/16)]:
        for w in [6,32]:
            model,_,_=learner(keys,n,w,q,r,[32,128,512,1024])
            for k,(_,_,a) in model.items():
                vs,_=outcomes(a,n,q,r)
                score=(a>COST)
                v=[(score[:,7:]).mean(),score[:,0].mean(),score[:,3].mean(),score[:,4].mean(),
                   1-score[:,5].mean(),score[:,6].mean(),a[:,0].mean()]
                v+=list(16*(vs-vs[:,:1]).mean(0)[1:])
                v.append(.5*(BONUS-COST)*r*16 if q==.5 else 0.)
                print(n,w,q,round(r,4),k,*[round(x,3) for x in v],flush=True)
