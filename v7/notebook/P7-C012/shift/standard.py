"""Codex (GPT-6) P7-C012. Secondary comparison on the council draws."""
from itertools import permutations
from functools import lru_cache
from pathlib import Path
import numpy as np
import argparse
import council
from three import START,B,M,write

original=council.agree


def polish(x):
    # Repeated row-then-column median subtraction. Keep the column
    # differences, with no need to estimate a separate grand constant.
    z=np.zeros_like(x[:,0])
    y=x.copy()
    for _ in range(40):
        y-=np.median(y,axis=2,keepdims=True)
        h=np.median(y,axis=1)
        y-=h[:,None,:]
        z+=h
        if abs(h).max()<1.e-12:break
    return z


def least_absolute(x):
    # Three rows. After elimination of each column median, minimize
    # sum of column ranges over the remaining two row offsets.
    assert x.shape[1:]==(3,8)
    u=x[:,1]-x[:,0]
    v=x[:,2]-x[:,0]
    w=v-u
    aa=[]
    bb=[]
    for a,b in [(u[:,:,None],v[:,None,:]),(u[:,:,None],u[:,:,None]+w[:,None,:]),
                (v[:,:,None]-w[:,None,:],v[:,:,None])]:
        a,b=np.broadcast_arrays(a,b)
        aa.append(a.reshape(len(x),-1))
        bb.append(b.reshape(len(x),-1))
    a,b=np.concatenate(aa,1),np.concatenate(bb,1)
    loss=lambda vals,p:abs(vals[:,None,:]-p[:,:,None]).sum(2)
    cost=loss(u,a)+loss(v,b)+loss(w,b-a)
    active=cost<=cost.min(1,keepdims=True)+1.e-12
    mean=lambda p:(active*p).sum(1)/active.sum(1)
    r=np.stack([np.zeros(len(x)),mean(a),mean(b)],1)
    y=x-r[:,:,None]
    z=np.median(y,axis=1)
    assert np.max(abs(abs(y-z[:,None,:]).sum((1,2))-.5*cost.min(1)))<1.e-9
    return z


@lru_cache()
def weights():
    # Every possible set of distinct changed sites, one per adviser.
    design=np.hstack([np.tile(np.eye(8),(3,1)),np.repeat(np.eye(3)[:,1:],8,0)])
    sets=np.array(list(permutations(range(8),3)))
    mask=np.ones((len(sets),3,8))
    mask[np.arange(len(sets))[:,None],np.arange(3),sets]=0.
    mask=mask.reshape(len(sets),24)
    inverse=np.linalg.pinv(mask[:,:,None]*design[None])*mask[:,None,:]
    return design,mask,inverse


def trim(x):
    design,mask,inverse=weights()
    flat=x.reshape(-1,24)
    params=flat@inverse.transpose(0,2,1)
    loss=((params@design.T-flat[None])**2*mask[:,None,:]).sum(2)
    return params[loss.argmin(0),np.arange(len(x)),:8]


def add(x):
    rules,raw,nested=original(x)
    rules.update(polish=polish(x),lad=least_absolute(x),trim=trim(x))
    return rules,raw,nested


def failure():
    # Label first two advisers and first five sites one, others zero.
    # Alter six entries in top right and fifteen in bottom left.
    z=np.arange(13)<5
    row=np.arange(7)<2
    gap=z[None,:].astype(int)-row[:,None].astype(int)
    mask=np.zeros_like(gap)
    mask[:2,5:8]=1
    for i in range(5):mask[2+i,(i+np.arange(3))%5]=1
    y=gap*mask
    assert mask.sum(0).max()==3 and mask.sum(1).max()==3
    assert abs(y-gap).sum()==20<abs(y).sum()==21
    assert not np.median(y,axis=1).any()
    center=np.median(y-y[0],axis=1)
    est=np.median(y-center[:,None],axis=0)
    assert not est.any()


def run(root,left,right):
    assert council.agree is original
    failure()
    council.agree=add
    try:
        for j in range(left,right):
            d=council.test(START+j,M)
            with np.load(root/f'council{j:02}.npz') as saved:
                assert all(np.array_equal(saved[k],d[k]) for k in saved.files)
            keep={k:d[k] for k in ('s_align','s_lad','s_polish','s_trim','s_sharp','records',
                 'i_align','i_lad','i_polish','i_trim','i_sharp','c_align','c_lad','c_polish',
                 'c_trim','c_sharp')}
            np.savez(root/f'standard{j:02}.npz',**keep)
            print(j,flush=True)
    finally:council.agree=original


def score(root,dest):
    rows=[]
    for j in range(B):
        with np.load(root/f'standard{j:02}.npz') as x:
            rows.append(dict(block=j,**{k:x[k].mean() for k in x.files}))
    dest.mkdir(exist_ok=True,parents=True)
    write(dest/'standard.csv',rows)
    for k in list(rows[0])[1:]:
        print(k,'%.10f'%np.mean([x[k] for x in rows]))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=['run','score'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=[0,B])
    p.add_argument('--dest',type=Path,default=Path(__file__).parent)
    a=p.parse_args()
    if a.task=='run':run(a.root,*a.blocks)
    else:score(a.root,a.dest)
