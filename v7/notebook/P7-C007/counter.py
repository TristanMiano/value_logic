"""Can the same agent preserve, spend on and revise BOTH former currencies?"""
from itertools import product
from pathlib import Path
import argparse
import json
import numpy as np

from quay import Trader
from support import table


BITS = np.array(list(product((-1,1),repeat=2)))
PROMPT = np.c_[np.ones(4),BITS,np.full(4,.65)]
NEWS = np.array(list(product((-1,0,1),repeat=2)))
NEXT = np.where(NEWS[None,:,:]==0,BITS[:,None],NEWS[None,:,:])
MAPPED = 2*(NEXT[:,:,0]==1)+(NEXT[:,:,1]==1)


def widen(g,lo,hi,radius,center,band):
    mid = (lo+hi)/2
    half = (hi-lo)/2
    baseline = g[:,:,1,None]+g[:,:,2:6]@mid.transpose(0,2,1)
    error = np.abs(g[:,:,2:6])@half.transpose(0,2,1)
    news = np.c_[np.ones(9),NEWS,np.full(9,center)]
    span = np.c_[np.zeros(9),band*(NEWS==0),np.full(9,radius)]
    a = baseline[:,:,:,None]+(g[:,:,6:]@news.T)[:,:,None,:]
    b = error[:,:,:,None]+(np.abs(g[:,:,6:])@span.T)[:,:,None,:]
    lower = np.empty_like(lo)
    upper = np.empty_like(hi)
    for k in range(4):
        lower[:,k] = (a-b)[:,:,MAPPED==k].min(axis=2)
        upper[:,k] = (a+b)[:,:,MAPPED==k].max(axis=2)
    return np.tanh(lower),np.tanh(upper)


def allowed(lo,hi):
    floors = np.where(BITS==1,lo[...,1:3],-hi[...,1:3])
    return (lo[...,0]>.001).all(axis=1) & (floors>.35*hi[...,:1]+.00001).all(axis=(1,2))


def candidate(g,radius,center,band):
    lo = Trader(g).see(PROMPT,6)
    hi = lo
    ix = np.arange(len(g))
    for t in range(110):
        good = allowed(lo,hi)
        if not good.any():
            return
        lo,hi,g,ix = (v[good] for v in [lo,hi,g,ix])
        x,y = widen(g,lo,hi,radius,center,band)
        if (x>lo).all() and (y<hi).all():
            break
        lo = np.minimum(lo,x-1.e-6)
        hi = np.maximum(hi,y+1.e-6)
    for pad in (1.e-5,1.e-8,1.e-4):
        L,H = lo-pad,hi+pad
        x,y = widen(g,L,H,radius,center,band)
        good = allowed(L,H)&np.all((x>L+1.e-10)&(y<H-1.e-10),axis=(1,2))
        if good.any():
            yield ix[good],L[good],H[good]
            return


def results(folder,tasks,band=.01,radius=.1,center=.65):
    for name in tasks:
        path = folder/'scratch'/('island_'+name+'.npz')
        z = np.load(path)
        genomes = z['pop'][:,-1]
        for ids,L,H in candidate(genomes,radius,center,band):
            for i,l,h in zip(ids,L,H):
                yield dict(task=name,seed=int(z['seeds'][i]),gen=int(z['gens'][-1]),
                           index=int(i),key=int(z['key']),
                           genes=[[x.hex() for x in r] for r in genomes[i]],
                           lower=[[x.hex() for x in r] for r in l],
                           upper=[[x.hex() for x in r] for r in h],
                           radius=str(radius),center=str(center),band=str(band))


if __name__ == '__main__':
    from counterproof import check_both

    p = argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('tasks',nargs='+')
    p.add_argument('--write',type=Path)
    a = p.parse_args()
    rows = []
    for radius,center in [(1.4,0),(.4,0),(.1,.65),(0,.65),(0,0)]:
        for data in results(a.folder,a.tasks,.01,radius,center):
            check_both(data)
            rows.append({k:v for k,v in data.items() if k not in ('genes','lower','upper')})
            if radius==.1 and a.write is not None:
                a.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')
                a.write = None
    if rows:
        table(a.folder,'pairs',rows)
    print('validated',len(rows))
