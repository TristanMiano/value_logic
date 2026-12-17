"""Load trained teachers on CPU. Each scorer acts in the learner's own colors."""
from pathlib import Path
import sys
import numpy as np
from banks import path, N, START, RIVAL, costs
from forest import board_features,G,PICK
from roster import NAMES

MAIN=('win','lose','random_win','margin','edge','derivative','initiative','count',
      'broad','space','process','blind','broken','negated','mixed','blur','victories',
      'one_of_two','one_of_many','dual','joint')
TWINS=('one_of_two','joint','count')
HEAVY=('win','count','one_of_two','one_of_many','joint')
BASIC=('raw','compact','tactical4')
LABELS=(*MAIN,*(s+'_b' for s in TWINS),*(s+'_4' for s in HEAVY),*BASIC)
assert len(set(LABELS))==len(LABELS)
D=len(LABELS)


def reader(x,y,factor=.15):
    d=x.shape[-1]
    z=(x[:,0]-x[:,1]).astype('f8')
    g=z.T@z
    k=factor*np.trace(g)/d
    w=np.linalg.solve(g+max(k,1.e-12)*np.eye(d),z.T@y)
    return w.astype('f4')


def trunk(file,u):
    j=NAMES.index(u)
    weights=[(file[b][j].copy(),file[c][j].copy()) for b,c in
             [('arr_0','arr_4'),('arr_1','arr_5'),('arr_2','arr_6')]]
    def apply(x):
        for w,b in weights:
            x=np.maximum(x@w+b,0.)
        return x
    return apply


def make(work,n,i,width=32,verify=False,labels=LABELS):
    folder=path(work,n,i)
    with np.load(folder/'users.npz') as p:
        values=costs(p['v'])[...,PICK]
        t=values[:,0]-values[:,1]
        x=p['features'].copy()
    functions={}
    for role,names in [('a',MAIN),('b',TWINS)]:
        with np.load(folder/f'final{width}_{role}.npz') as f:
            mean,sd=f['mean'].ravel(),f['sd'].ravel()
            file=dict(f)
        for name in names:
            tag=name if role=='a' else name+'_b'
            if tag not in labels and tag+'_4' not in labels:
                continue
            h=trunk(file,name)
            def prepare(z,h=h,mean=mean,sd=sd):
                return h((z-mean)/sd)
            train=prepare(x[:N])
            for fac,option in ((.15,tag),(4.,tag+'_4')):
                if option in labels:
                    w=reader(train,t[:N],fac)
                    functions[option]=lambda z,fn=prepare,w=w:fn(z)@w
    sd=x[:N].reshape(-1,x.shape[-1]).std(0,dtype=np.float64).clip(.1).astype('f4')
    for label in BASIC:
        if label in labels:
            sel=slice(None) if label=='raw' else slice(-10,None)
            w=reader(x[:N,:,sel]/sd[sel],t[:N],4. if label=='tactical4' else .15)
            functions[label]=lambda z,sel=sel,w=w:(z[...,sel]/sd[sel])@w
    assert set(labels)==set(functions)
    def apply(z):
        return np.stack([functions[name](z) for name in labels],axis=-2)
    if verify:
        q=slice(START,RIVAL)
        pred=apply(x[q])
        observed=np.sign(pred[:,0]-pred[:,1])*t[q,None]
        rho=observed.sum(0)/np.abs(t[q]).sum(0).clip(1.e-6)
        with np.load(folder/f'profile{width}_b.npz') as record:
            ref=record['2048_usual_task'][2]
            for u,name in enumerate(labels):
                if name in MAIN:
                    compare=ref[NAMES.index(name),0,PICK]
                elif name.endswith('_b'):
                    compare=ref[NAMES.index(name[:-2]),1,PICK]
                elif name=='raw':
                    compare=record['usual_direct'][PICK]
                else:
                    continue
                if np.max(abs(rho[u]-compare))>.01:
                    raise ValueError((name,n,i,np.max(abs(rho[u]-compare))))
    return apply


if __name__=='__main__':
    for n in (8,12):
        for w in (32,96):
            make(Path(sys.argv[1]),n,0,w,True)
            print('transfer matches original reads',n,w)
