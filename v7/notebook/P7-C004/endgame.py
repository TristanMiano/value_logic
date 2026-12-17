"""Static geometric inputs, rewards, and orbit-separated teaching in chess."""
from pathlib import Path
import numpy as np
from royal import TOTAL, DRAW

TEACHERS = ('win','lose','discount','pace','check','box','choices','approach',
            'protection','error','scatter','permuted')
RECIPIENTS = ('win','finish','horizon','defend','shelter','danger','exits','slip',
              'adjacent','push','grace','variety')
KINDS = ('rook','queen')


def orbit():
    # Partition triples by the eight symmetries. No color exchange.
    p = np.arange(64)
    i, j = p//8,p%8
    sq = np.stack([u*8+v for u,v in ((i,j),(j,i),(7-i,j),(7-j,i),
                                     (i,7-j),(j,7-i),(7-i,7-j),(7-j,7-i))])
    v = 64**2*sq[:,:,None,None]+64*sq[:,None,:,None]+sq[:,None,None,:]
    return v.min(0).reshape(-1)


def columns(i):
    return np.stack((i//4096,i//64%64,i%64),axis=-1)


def geometry(index):
    # Invariant distances. No turn-specific features, check or side-to-move table.
    c = columns(index)
    a = np.stack([c//8,c%8],-1).astype(np.float32)
    edge = np.minimum(a,7-a)
    sep = abs(a - np.roll(a,-1,axis=1))
    u = np.concatenate([edge,sep],axis=1)
    data = np.sort(u,axis=2).reshape(len(c),-1)
    lookup = np.eye(8,dtype=np.float32)[data.astype(int)]
    # Retain axis association between distances (also invariant).
    t = (u[...,0]-u[...,1])/7
    i,j = np.triu_indices(u.shape[1],k=1)
    # Include the indicator of axis equality. Ray obstruction has to be learned.
    return np.concatenate([data/7,lookup.reshape(len(c),-1),t[:,i]*t[:,j],
                           sep[...,0]==sep[...,1]],1)


def outcomes(game):
    a,r,b = columns(np.arange(TOTAL)).T
    legal, check, v = (game[i] for i in ('legal','check','v'))
    black,w = game['black'],game['w']
    x,y = b//8, b%8
    def distance(a,b):
        return np.maximum(abs(a//8-b//8),abs(a%8-b%8))
    space = (black>=0).sum(1)
    escape = (black == TOTAL).any(1)
    # Number of squares on defender's side of both orthogonal axes through the major piece.
    box = np.where(x==r//8,8,np.where(x<r//8,r//8,7-r//8))
    box *= np.where(y==r%8,8,np.where(y<r%8,r%8,7-r%8))
    d = np.minimum(v,42)
    speed = np.maximum(0,1-d/42.)
    # Assume the first defender move is random, then perfect play.
    j = np.where(black>=0,np.minimum(1+w[black],42),0)
    best = np.where(space>0,np.where(black>=0,j,42).min(1),d)
    avg = np.where(space>0,j.sum(1)/np.maximum(space,1),d)
    edge = np.minimum(np.minimum(x,y),np.minimum(7-x,7-y))
    aa, bb = distance(a,b), distance(r,b)
    # A deterministic nonlinear score designed independently of any learning.
    mix = (3*(aa+bb)+edge*edge+box+7*space+17*check)%23
    ok = v<DRAW
    teach = np.column_stack([ok, ~ok, ok*.91**(v/2.), speed, check, -box, -space,
                             -aa, distance(a,r)==1, d-avg, mix, ok]).astype(np.float32)
    teach[~legal] = 0
    # For students. Speed conditional on success, deadline and reply-based alternatives.
    target = np.column_stack([ok,speed,ok&(v<=12),ok*(1+edge),ok*(8-space),
                              escape,space,1-avg/42.,distance(a,r),-np.minimum.reduce([r//8,r%8,7-r//8,7-r%8]),
                              (d-best),aa*bb]).astype(np.float32)
    target[~legal] = 0
    return teach,target


class Board:
    def __init__(self, work, name):
        self.name = name
        z = dict(np.load(Path(work)/(name+'.npz')))
        self.game = z
        self.train, self.jobs = outcomes(z)
        self.key = orbit()
        self.all = np.flatnonzero(z['legal'])
        self.canon = np.unique(self.key[self.all])
        self.view = geometry(np.arange(TOTAL))
        assert len(self.canon)==28056
        assert (z['legal'][self.key[self.all]]).all()
        for data in (self.view,self.train,self.jobs):
            np.testing.assert_array_equal(data[self.key[self.all]],data[self.all])
        self.prefix = np.flatnonzero(z['free'])
        self.link = z['white'][self.prefix]

    def split(self,k):
        root = np.random.default_rng([6811,k])
        draw = root.permutation(self.canon)
        a,b = draw[:8192],draw[8192:16384]
        pupil = draw[16384:17408]
        translate = draw[17408:18432]
        test = draw[18432:]
        assert len(set(np.concatenate([a,b,pupil,translate,test])))==len(self.canon)
        ok = np.zeros(TOTAL,bool)
        ok[test] = True
        use = ok[self.key[self.link]] & (self.link>=0)
        # Sample one white parent per orbit with at least 2 available held-out children.
        idx = np.flatnonzero((self.key[self.prefix]==self.prefix)&(use.sum(1)>=2))
        subset = root.choice(idx,4096,replace=False)
        allow = use[subset]
        pairs = np.where(allow,root.random(allow.shape),2.).argsort(1)[:,:2]
        pair = np.take_along_axis(self.link[subset],pairs,axis=1)
        assert ok[self.key[pair]].all()
        return a,b,pupil,translate,test,pair
