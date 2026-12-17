"""What does a different teaching interest buy at the same label budget?"""
from pathlib import Path
import sys
import numpy as np
import torch
from tutors import Stack,NAMES,WIDTHS,DEVICE
from audit_net import (N,ANCHOR,START,RIVAL,TOTAL,C,user_data,path,tensor,diff,ridge,
                       fraction,compare,save)

SIZES=(16,64,256)
RULES=('ridge','heavy','strong','self','peer','basic','ensemble','calibrate',
       'direction','swap','raw','compact','raw_heavy','compact_heavy')


def restore(work,n,index,width,role):
    with np.load(path(work,n,index)/f'final{width}_{role}.npz') as model:
        assert int(model['step'])==2048
        mean,sd=model['mean'],model['sd']
        stack=Stack(mean.shape[-1],width,0)
        stack.assign([model[f'arr_{j}'] for j in range(len(stack.parameters))])
    def run(u,save=(2,)):
        return stack.features(tensor((u-mean)/sd),save)
    return run


def raw(features,size,small=False):
    x=tensor(features)
    x=x[...,-10:] if small else x
    scale=x[:size].flatten(0,1).std(0,unbiased=False).clamp_min(.1)
    return diff(x/scale)[None]


def probe(data,hidden,size):
    t=data['t']
    r=slice(0,size)
    a=slice(ANCHOR,START)
    q=slice(START,TOTAL)
    b=raw(data['features'],size)
    u=raw(data['features'],size,True)
    # Each prediction in this bank uses its own training data only.
    truth=t[r]
    h=torch.cat(hidden,0)
    def predict(z,c=.15):
        return ridge(z[:,r],truth,z[:,q],reg=c)
    s,coef=ridge(h[:,r],truth,h[:,q],want_beta=True)
    def translation(source,target):
        # Match the teacher's prediction on unlabeled pairs. By linearity
        # this equals fitting a full translation then composing the reader.
        goal=source[:,a]@coef
        return ridge(target[:,a],goal,target[:,q])
    other=h.roll(C,0)
    anchor=translation(h,other)
    guesses=dict(ridge=s,heavy=predict(h,1.),strong=predict(h,4.),
        self=translation(h,h),peer=anchor,basic=translation(h,b.expand(C*2,-1,-1)),
        ensemble=.5*(s+s.roll(C,0)),calibrate=.5*(anchor+anchor.roll(C,0)),
        direction=.5*(anchor+s.roll(C,0)),swap=other[:,q]@coef,
        raw=predict(b),compact=predict(u),raw_heavy=predict(b,1.),compact_heavy=predict(u,1.))
    assert tuple(guesses)==RULES
    out={}
    for typ,sl in [('usual',slice(None,RIVAL-START)),('further',slice(RIVAL-START,None))]:
        for name,scores in guesses.items():
            z=scores[:,sl]
            value=fraction(z,t[q][sl])
            key=f'{typ}_{size}_{name}'
            if z.size(0)>1:
                value=value.view(2,C,-1).mean(0)
                out[key+'_agree']=compare(z[:C],z[C:]).mean((1,2))
            out[key]=value
    return out


def run(work,n,i,width):
    folder=path(work,n,i)
    dest=folder/f'probe{width}.npz'
    if dest.exists():
        return
    data=user_data(work,n,i)
    hidden=[]
    for role in ('a','b'):
        y,z=restore(work,n,i,width,role)(data['features'])
        hidden.append(diff(z))
    out={}
    for size in SIZES:
        out.update(probe(data,hidden,size))
    with np.load(folder/f'profile{width}_b.npz') as f:
        for s in ('usual','further'):
            orig=f[f'2048_{s}_task'][2].mean(1)
            current=out[s+'_256_ridge'].cpu().numpy()
            assert np.max(np.abs(current-orig))<.001
    save(dest,out)
    print(n,i,width,flush=True)


if __name__=='__main__':
    work=Path(sys.argv[1])
    for x in map(int,sys.argv[2:]):
        for width in WIDTHS:
            run(work,8 if x<1000 else 12,x%1000,width)
