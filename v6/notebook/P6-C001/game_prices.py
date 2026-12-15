"""Hold the evaluator and game tree fixed across old and new fits."""
import numpy as np
from erase import game, ROOT, CHILD, TEST, DRAW, CELL, CHANGES, CUT, TARGET, pick, first_test, replace


def no_exchange():
    return np.array([[[game.idx[replace(game.states[i],j,0)]
                        for j in np.flatnonzero(CELL[i]==-1)] for i in row] for row in CHILD])


FOIL=no_exchange()


def read(x,train,label=None):
    if x.ndim==1:
        x=x[:,None]
    if label is None:
        label=game.Y[:,1]
    t=label[train].mean(0)
    a=x.astype(float)-x[train].astype(float).mean(0)
    return t+a@np.linalg.lstsq(a[train],label[train]-t,rcond=1.e-7)[0]


def stairs(x,train,n=8):
    if x.ndim==1:
        x=x[:,None]
    z=x.astype(float)
    m=n//z.shape[1]
    knots=np.quantile(z[train],np.arange(1,m)/m,axis=0)
    return np.column_stack([z,*[np.maximum(0.,z-k) for k in knots]])


def early(x,train,n=8):
    a=x.astype(float)-x[train].astype(float).mean(0)
    v=np.linalg.svd(a[train],full_matrices=False)[2][:n].T
    return a@v


def score_comparison(values):
    scalar=values[:,0]
    def two(x):
        return pick(np.sort(x,axis=2)[:,:,:2].mean(2))
    out=dict(native=pick(scalar[CHILD]),inverse=pick(-scalar[CHILD]),
             earlier=two(scalar[TEST]),foil=two(scalar[FOIL]),
             lowest=pick(scalar[TEST].min(2)),allmean=pick(scalar[TEST].mean(2)))
    for q in range(1,5):
        out["ask"+str(q)]=first_test(scalar,q)
    return out


def probes(l1,l2,z,train):
    values=dict(score=z[:,0],spline=stairs(z[:,0],train),hidden=l2,
                first=early(l1,train),allfirst=l1,cells=game.inputs[:,:19],
                features=game.inputs)
    if z.shape[1]>1:
        values.update(both=z,both8=stairs(z,train))
    return {key:read(x,train) for key,x in values.items()}


def decisions(part):
    parents=[s for i,s in enumerate(game.states) if part[i]==2 and s in game.tree]
    pools=[[game.idx[u] for u in game.tree[s]] for s in parents if len(game.tree[s])>1 and
           all(u in game.tree for u in game.tree[s])]
    ids=np.array([cs+[cs[-1]]*(9-len(cs)) for cs in pools])
    valid=np.arange(9)[None,:]<np.array([len(u) for u in pools])[:,None]
    return ids,valid


def group_prize(s,ids,valid):
    y=game.Y[ids,1]
    z=s[ids]
    best=valid&(z==z.max(1,keepdims=True))
    return np.mean((best*y).sum(1)/best.sum(1))


def split(part):
    level=np.full(len(CELL),-1)
    np.maximum.at(level,game.after,part[game.parents])
    return level
