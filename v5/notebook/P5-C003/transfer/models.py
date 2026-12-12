"""Paired four-layer value teachers and small linear readers, CPU."""
import numpy as np
import torch
from solve import argbest


torch.set_num_threads(1)


def fresh(dims,block):
    # A single shared initialization for a comparison, redrawn per group.
    rng=np.random.default_rng([53129,block])
    return [rng.uniform(-d**-.5,d**-.5,size=(d+1,n)).astype('f')
            for d,n in zip(dims,dims[1:])]


def forward(x,parameters,orientation=None):
    y=x
    for i,(w,b) in enumerate(zip(parameters[::2],parameters[1::2])):
        y=torch.bmm(y,w)+b
        if i<4:
            y=torch.relu(y)
            if i==0:
                first=y
            if i==3:
                last=y
    if orientation is not None:
        y=y*orientation
    return first,last,y


def fitnet(x,target,mask,train,block,steps=640,width=64,chunk=12,batch=128,keep=False):
    # target: state, move, task, in pairs +g,-g. Fitting a negative head
    # is implemented by sign reversal of the final output. If target pairs
    # differ only by sign the two optimization problems are identical.
    n,d=x.shape
    nb,na,count=target.shape
    assert nb==n and count%2==0 and chunk%2==0
    init=fresh([d]+[width]*4+[na],block)
    tx=torch.as_tensor(x,dtype=torch.float32)
    weight=torch.as_tensor(mask/mask.sum(1,keepdims=True),dtype=torch.float32)
    ids=np.random.default_rng([53130,block]).choice(train,size=(steps,batch))
    ids=torch.as_tensor(ids,dtype=torch.long)
    for start in range(0,count,chunk):
        sel=slice(start,min(start+chunk,count))
        size=sel.stop-sel.start
        y=target[:,:,sel]
        # Fit in standardized monetary units, sharing a single scale and
        # intercept across all action labels within a task.
        mean=(y[train]*weight[train].numpy()[:,:,None]).sum(axis=1).mean(axis=0)
        var=(((y[train]-mean)**2)*weight[train].numpy()[:,:,None]).sum(axis=1).mean(axis=0)
        std=np.maximum(np.sqrt(var),.05)
        sign=np.tile([1,-1],size//2)
        label=torch.as_tensor(((y-mean)/std*sign).transpose(0,2,1).copy(),dtype=torch.float32)
        params=[]
        for layer in init:
            for a in (layer[:-1],layer[-1:]):
                params.append(torch.nn.Parameter(torch.from_numpy(a).repeat(size,1,1)))
        opt=torch.optim.Adam(params,lr=.002,fused=True)
        for ix in ids:
            _,_,z=forward(tx[ix].expand(size,-1,-1),params)
            obj=(((z-label[ix].transpose(0,1)).square())*weight[ix]).sum()/batch
            opt.zero_grad(set_to_none=True)
            obj.backward()
            opt.step()
        with torch.no_grad():
            f,l,z=forward(tx.expand(size,-1,-1),params)
            F=f.numpy().astype(float)
            L=l.numpy().astype(float)
            q=z.numpy().astype(float)*(sign*std)[:,None,None]+mean[:,None,None]
            assert np.all(np.isfinite(q))
            weights=None if not keep else dict(
                **{f"p{i}":w.detach().numpy().copy() for i,w in enumerate(params)},
                scale=sign*std,intercept=mean)
        yield sel,F,L,q,weights


def reader(game,hidden,train,labels,penalty=.01):
    """One ridge fit per action, unpenalized intercept, equal total row mass per state.
    The returned weights map the unstandardized inputs, with a trailing intercept,
    to the action values. Multiple label sets use the same linear operator.
    """
    mu=hidden[train].mean(0)
    scale=np.maximum(hidden[train].std(0),.01)
    x=np.column_stack(((hidden-mu)/scale,np.ones(len(hidden))))
    d=x.shape[1]
    coef=np.empty((game.na,d,labels.shape[1]))
    for a in range(game.na):
        rows=train[game.legal[train,a]]
        y=labels[game.row[rows,a]]
        if len(rows)==0:
            # A genuinely absent action gets a global mean, never an oracle.
            trainrows=game.row[train]
            coef[a]=0
            coef[a,-1]=labels[trainrows[trainrows>=0]].mean(axis=0)
            continue
        weight=1./game.num[rows]
        wa=x[rows].T*weight/weight.sum()
        mat=wa@x[rows]
        mat.flat[::d+1]+=penalty
        mat[-1,-1]-=penalty
        coef[a]=np.linalg.solve(mat,wa@y)
    coef[:,:-1]/=scale[None,:,None]
    coef[:,-1]-=np.einsum("j,ijk->ik",mu,coef[:,:-1])
    return coef


def predict(game,hidden,coef):
    x=np.column_stack((hidden,np.ones(game.n)))
    out=np.empty((game.L,coef.shape[2]))
    for a in range(game.na):
        states=np.flatnonzero(game.legal[:,a])
        out[game.row[states,a]]=x[states]@coef[a]
    return out


def grade(game,features,train,test,targetq,pay,penalty=.01):
    pred=predict(game,features,reader(game,features,train,targetq,penalty))
    return game.evaluate(pay,argbest(pred,game.offset),test)
