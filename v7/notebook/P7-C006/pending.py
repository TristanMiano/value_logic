"""Conditional closing cost of a provisional assignment.
Data consist of prices and receipt models, not hidden activation probes.
"""
from office import np, influence, D, route, GAMMA
from support import grade,table,meanrow
from itertools import product
from pathlib import Path
import sys

G=4
STOCK=np.array(list(product(np.arange(G),repeat=D)))
CONTINGENCY=np.r_[np.zeros((1,D),int),np.eye(D,dtype=int)]
FINAL,DELIVERY=np.unique((STOCK[:,None,:]+CONTINGENCY[None]).reshape(-1,D),
                         axis=0,return_inverse=True)
DELIVERY=DELIVERY.reshape(-1,4)
S=len(STOCK)
F=len(FINAL)
BASIS=np.eye(F)[DELIVERY]
U=(FINAL.astype(float)**2).sum(-1)/2
X,Y=np.triu_indices(S,k=1)
THERE=STOCK[X]-STOCK[Y]
DIST=abs(THERE).sum(-1)
MID=(STOCK[X]+STOCK[Y])/2
BLANK=BASIS[X,0]-BASIS[Y,0]
BETA=.3
SIGMA=.02
RING=np.array([[2,0,1],[2,1,0],[1,2,0],[0,2,1],[0,1,2],[1,0,2]])
CLOSURE=(DIST==1)
CROSS=(DIST==2)&(THERE.sum(-1)==0)
WALK=CLOSURE|CROSS
SWITCHES=[('local',CLOSURE),('turn',WALK),('small',DIST<=3),('full',DIST>0)]


def opinions(seed,examples=512):
    p=route(1,seed)[0]
    g=np.random.default_rng([3959,seed])
    # Individual handoff histories with a uniform prior.
    v=g.multinomial(examples,p)
    return p,(v+1/3)/(examples+1)


def ledger(a,cap=BETA):
    m=cap*(MID@influence(a).T)/(G-1)
    prob=np.c_[1-m.sum(-1),m]
    assert prob.min()>-1.e-12
    return m,prob


def rows(prob):
    return np.einsum('ej,ejk->ek',prob,BASIS[X]-BASIS[Y])


def decompose(u,epsilon=1.e-10):
    left,s,v=np.linalg.svd(u,full_matrices=False)
    k=(s>epsilon).sum()
    plus=(v[:k].T/s[:k])@left[:,:k].T
    missing=np.eye(u.shape[1])-v[:k].T@v[:k]
    return plus,missing,k,s[k-1]


def stats(m,query=BLANK):
    plus,null,k,least=decompose(m)
    ok=np.max(abs(query@null),-1)<1.e-7
    growth=np.linalg.norm(query@plus,axis=1)
    return dict(rank=k,regular=least,identified=ok.mean(),rms=np.sqrt((growth*growth).mean()),
                maximum=growth.max(),relative=least/np.linalg.norm(m,ord=2),
                error=np.mean(abs(query@plus@(m@U)-query@U)))


def bids(a):
    m,p=ledger(a)
    value=(THERE*(MID+m)).sum(-1)
    z=rows(p)
    assert abs(value-z@U).max()<1.e-10
    return value,z
