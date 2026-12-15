"""Ordinary stopping-value experiments on held-out sets of tic-tac-toe boards."""
from game_prices import CELL,ROOT,CHILD,TEST,FOIL,DRAW,CHANGES,game
from erase import LEFT
import numpy as np


def symmetry():
    b=CELL.reshape(-1,3,3)
    rows=[np.rot90(v,k,axes=(1,2)).reshape(-1,9)@(3**np.arange(9))
          for v in (b,b[:,:,::-1]) for k in range(4)]
    return np.stack(rows).min(0)


GROUP=symmetry()
DECISIVE=np.unique(GROUP[ROOT[CHANGES]])
FLAT=np.unique(GROUP[ROOT[~CHANGES]])
assert len(DECISIVE)==22 and len(FLAT)==17


def rng(seed,step):
    return np.random.default_rng([seed,1097,step])


def partition(seed):
    g=rng(seed,1)
    chosen=np.r_[g.choice(DECISIVE,4,replace=False),g.choice(FLAT,4,replace=False)]
    roots=np.isin(GROUP[ROOT],chosen)
    # Include every move, every counterfactual query and the same-cost
    # earlier control, withheld together with all their symmetry orbits.
    ids=np.concatenate([a[roots].ravel() for a in (ROOT,CHILD,TEST,FOIL)])
    train=(~np.isin(GROUP,GROUP[ids]))&(LEFT<9)
    assert not train[ids].any()
    return train,roots


def rewards(name):
    if name=="step":
        # One unit if termination occurs on the *next* move. An
        # already ended game has no next move.
        ends=(~game.continuing[game.after]).astype(float)
        n=len(CELL)
        return np.bincount(game.parents,ends,minlength=n)/np.maximum(
            1,np.bincount(game.parents,minlength=n))
    return game.old_target


def initial(seed,models,width=8):
    shape=(46,64,width,2)
    g=rng(seed,3)
    out=[]
    for a,b in zip(shape,shape[1:]):
        for sh in ((a,b),(b,)):
            p=g.uniform(-1./np.sqrt(a),1./np.sqrt(a),size=sh)
            out.append(np.stack([p for role in models]).astype("f"))
    return out


def features(names):
    a=np.stack([game.inputs for _ in names])
    for i,key in enumerate(names):
        if key.startswith("cells"):
            a[i,:,19:]=0.
    return a


def train_cases(seed,names,steps=1200,batch=256,lr=.002,keep=(),width=8,rep=0):
    """Separate optimization for each model, shared data and initial tensors.

    Scalar-only processes use no second head. A common second slot in
    the packed computation has zero gradient and its parameters are
    discarded. Adam is componentwise and there is no norm clipping.
    """
    import torch
    torch.set_num_threads(1)
    hold,roots=partition(seed)
    seed=seed+1000000*rep
    def tensor(a):
        return torch.tensor(a,dtype=torch.float32)
    params=[tensor(p).requires_grad_() for p in initial(seed,names,width)]
    opt=torch.optim.Adam(params,lr=lr)
    x=tensor(features(names))
    goal=tensor(np.stack([rewards(key) for key in names]))
    stop=tensor(~game.continuing)
    aux=tensor([name.endswith("_stop") for name in names])[:,None]
    weights=np.ones((len(names),len(CELL)))
    for i,name in enumerate(names):
        if name=="late":
            weights[i,LEFT==1]=32.
    weights=tensor(weights/weights[:,hold].mean(1,keepdims=True))
    pool=rng(seed,5).choice(np.flatnonzero(hold),(steps,batch))
    ids=torch.tensor(pool,dtype=torch.long)
    for step in range(steps):
        opt.zero_grad(set_to_none=True)
        ix=ids[step]
        a=x[:,ix,:]
        for k in (0,2,4):
            a=torch.bmm(a,params[k])+params[k+1][:,None,:]
            if k<4:
                a=torch.relu(a)
        score,logit=a.unbind(2)
        cost=weights[:,ix]*(score-goal[:,ix]).square()
        cost=cost+.1*aux*torch.nn.functional.binary_cross_entropy_with_logits(
            logit,stop[ix].expand_as(logit),reduction="none")
        cost.mean(1).sum().backward()
        opt.step()
        if step+1 in keep or step+1==steps:
            mats=[p.detach().numpy().copy() for p in params]
            out=[]
            for i,key in enumerate(names):
                f=[p[i] for p in mats]
                if not key.endswith("_stop"):
                    assert np.array_equal(f[-1][1:],initial(seed,names,width)[-1][i,1:])
                    f[-2],f[-1]=f[-2][:,:1],f[-1][:1]
                out.append(f)
            yield step+1,out


def outputs(model,name):
    x=features([name])[0].astype(float)
    layers=[]
    for k in (0,2,4):
        x=x@model[k]+model[k+1]
        if k<4:
            x=np.maximum(x,0.)
        layers.append(x)
    return layers
