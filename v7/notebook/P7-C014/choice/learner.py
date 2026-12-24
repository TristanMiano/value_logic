"""P7-C014 · Neural acquisition of prices. Usage: python learner.py DEST 5
Worker axis order within history and cost:
first, shared distinct, shared same, private distinct, private same.
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys
import numpy as np
import torch
from scipy.sparse.csgraph import shortest_path
from scipy.stats import t

import trial

N = 256
J = 384
GROUP = 8
AGES = [trial.AGES[i] for i in (0,2,3,4,7)]
STEPS = [0,32,128,512]
WIDTHS = [6,32]
COST = [0.,.025]
WORK = ['first','shared other','shared same','private other','private same']
LABEL = ['table','6','32','exact']
BITS = ((np.arange(N)[:,None]>>np.arange(8))%2)*2-1
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
X = torch.tensor(BITS,dtype=torch.float32)
COL = ['disagree','loss','mean_earnings','mean_bid','mae','sample_disagree',
       'sample_net','sample_loss','favorite_top','step_cost','positive_half']


def histories(index):
    rng = np.random.default_rng([140102,index])
    tapes = [trial.tape(rng,N,5) for _ in range(2)]
    a,b = trial.distinct(rng,N,1)
    xy = np.r_[a,b]
    distances = []
    for age in AGES:
        graphs = [trial.network(N,tapes,age,s)[0] for s in [1.,0.]]
        z = [shortest_path(g,method='D',directed=False,indices=xy,unweighted=True)
             for g in graphs]
        distances.append(np.stack([z[0][0],z[0][1],z[0][0],z[1][1],z[1][0]]))
    d = np.stack(distances,axis=0)
    v = np.stack([np.isfinite(d).astype(float),np.maximum(1-.025*d,0.)],axis=1)
    assert (np.diff(v,axis=0)>=0.).all()
    i,j = trial.distinct(rng,N,256)
    offers = np.stack([i,j,rng.uniform(-1,1,len(i))])
    return v,offers,np.array([a[0],b[0],a[0],b[0],a[0]])


def parameters(indices,w):
    rows = []
    for index in indices:
        pair = []
        for buyer in (0,1):
            rng = np.random.default_rng([140102,index,300,w,buyer])
            xx = []
            for fan,size in [(8,w),(w,w),(w,1)]:
                lim = 1./np.sqrt(fan) if size!=1 else 0.
                xx.extend([rng.uniform(-lim,lim,(fan,size)),
                           rng.uniform(-lim,lim,(1,size))])
            pair.append(xx)
        rows.extend([pair[0],*([pair[1]]*4)]*2)
    return [torch.nn.Parameter(torch.tensor(np.stack(e),dtype=torch.float32))
            for e in zip(*rows)]


def apply(net,x):
    a,b,c,d,u,v = net
    h = torch.relu(torch.bmm(x,a)+b)
    k = torch.relu(torch.bmm(h,c)+d)
    return (torch.bmm(k,u)+v).squeeze(2)


def records(indices,stage):
    x = []
    for index in indices:
        rng = np.random.default_rng([140102,index,800,stage])
        a,b = rng.integers(0,N,(2,512*32))
        x.extend([a,b,b,b,b]*2)
    return np.stack(x)


def fit(net,opt,idx,v):
    result = []
    ix = torch.from_numpy(idx)
    x = X[ix]
    y = torch.from_numpy(np.take_along_axis(v,idx,axis=1)).float()
    for i in range(513):
        if i in STEPS:
            with torch.no_grad():
                z = apply(net,X[None].expand(len(x),-1,-1))
                result.append(z.numpy().astype(float))
        if i==512:
            break
        sl = slice(i*32,i*32+32)
        loss = (apply(net,x[:,sl])-y[:,sl]).square().mean(1).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return np.stack(result,axis=1).clip(0.,1.)


def table(idx,v):
    n = len(v)
    preds = []
    for step in STEPS:
        if step==0:
            preds.append(np.zeros_like(v))
            continue
        mask = np.zeros_like(v,bool)
        sub = idx[:,:step*32]
        mask[np.arange(n)[:,None],sub] = True
        mean = np.take_along_axis(v,sub,axis=1).mean(axis=1,keepdims=True)
        preds.append(np.where(mask,v,mean))
    return np.stack(preds,axis=1)


def rates(offers,goal,v,z):
    # z rows x 2 costs x 5 people x 4 steps x N
    v = v[:,:,:,None,:]
    scale = np.arange(N)*2-N+1
    def gap(q):
        return np.sort(q,axis=-1)@scale/(N*(N-1))
    D = gap(z-z[:,:,:1])
    # E over distinct ordered pairs of (error[i]-error[j])**2 / 4
    L = np.var(z-v,axis=-1,ddof=1)/2
    i,j,p = offers.transpose(1,0,2)
    i = i[:,None,None,None,:].astype(int)
    j = j[:,None,None,None,:].astype(int)
    p = p[:,None,None,None,:]
    at = lambda q,r:np.take_along_axis(q,r,axis=-1)
    choice = at(z,i)-at(z,j)>p
    value = np.where(choice,at(v,i)-p,at(v,j))
    correct = np.maximum(at(v,i)-p,at(v,j))
    # Credit a uniformly selected maximizer if multiple items tie for first.
    best = z==z.max(-1,keepdims=True)
    top = at(best,goal[:,None,:,None,None])[...,0]/best.sum(-1)
    same_shape = lambda a: np.broadcast_to(a,L.shape)
    return np.stack([D,L,same_shape(v.mean(-1)),z.mean(-1),np.abs(z-v).mean(-1),
                     (choice!=choice[:,:,:1]).mean(-1),value.mean(-1),
                     (correct-value).mean(-1),top,same_shape(((v>0)*(1-v)).mean(-1)),
                     (z>.5).mean(-1)],axis=-1)


def run(start):
    indices = list(range(start,start+GROUP))
    data = [histories(j) for j in indices]
    values,offers,goals = [np.stack(q) for q in zip(*data)]
    models = [parameters(indices,w) for w in WIDTHS]
    opts = [torch.optim.Adam(m,lr=.01) for m in models]
    rows = []
    for stage,age in enumerate(AGES):
        idx = records(indices,stage)
        v = values[:,stage]
        u = v.reshape(-1,N)
        pred = [table(idx,u)]
        for m,opt in zip(models,opts):
            pred.append(fit(m,opt,idx,u))
        pred.append(np.broadcast_to(u[:,None,:],pred[0].shape))
        rows.append(np.stack([rates(offers,goals,v,
                           z.reshape(GROUP,2,5,len(STEPS),N)) for z in pred],axis=1))
    out = np.stack(rows,axis=1)
    assert out.shape == (GROUP,5,4,2,5,4,len(COL))
    assert np.isfinite(out).all()
    return out


def tests(x):
    def get(model,worker,cost=0,stage=2,step=3,col='disagree'):
        return x[:,stage,model,cost,worker,step,COL.index(col)]
    def gain(person,cost):
        return get(2,person,cost)-get(1,person,cost)
    return [
        ('loss free',get(1,0,col='loss')-get(2,0,col='loss'),.005,None),
        ('loss tax',get(1,0,1,col='loss')-get(2,0,1,col='loss'),.003,None),
        ('private other',gain(3,0),.03,None),
        ('shared same',-gain(2,0),.015,None),
        ('private same tax',gain(4,1),.02,None),
        ('shared same tax',-gain(2,1),.01,None),
        ('shared other fall',get(2,1,stage=1)-get(2,1),.005,None),
        ('private other rise',get(2,3)-get(2,3,stage=1),.01,None),
        ('late tax',get(2,1,1,4)-get(2,1,0,4),.008,None),
        ('precision',get(2,3,1)-get(2,3,1,step=1),.01,None),
        ('table',get(2,0,step=2,col='loss')-get(0,0,step=2,col='loss'),0.,None),
        ('gap',get(2,1)-get(3,1),0.,.01)]


def save(folder,x):
    folder.mkdir(parents=True,exist_ok=True)
    means = x.mean(axis=0)
    # Remove repeated optimal rows and the time-zero table (see plan).
    rows = [[c,m,q,p,k,*means[i,l,r,h,s]]
            for i,c in enumerate(AGES) for l,m in enumerate(LABEL)
            for r,q in enumerate(COST) for h,p in enumerate(WORK)
            for s,k in enumerate(STEPS)
            if (m!='table' or k>0) and (m!='exact' or k==512)]
    trial.write(folder/'mean.csv',['age','rule','cost','buyer','step',*COL],rows)
    tt = tests(x)
    crit = t.isf(.025/len(tt),J-1)
    rows = []
    for name,a,b,tol in tt:
        mu = a.mean()
        rad = crit*a.std(ddof=1)/np.sqrt(J)
        ok = mu-rad>b if tol is None else abs(mu-b)+rad<tol
        rows.append([name,mu,mu-rad,mu+rad,b,tol,int(ok)])
        print(name,*[round(v,6) for v in [mu,mu-rad,mu+rad]],int(ok))
    trial.write(folder/'tests.csv','name mean lower upper margin tolerance pass'.split(),rows)
    trial.write(folder/'units.csv',['history']+[name for name,*_ in tt],
                [[i,*[a[i] for _,a,_,_ in tt]] for i in range(J)])


def main(folder,jobs):
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        x = np.concatenate(list(pool.map(run,range(0,J,GROUP))),axis=0)
    save(folder,x)


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
