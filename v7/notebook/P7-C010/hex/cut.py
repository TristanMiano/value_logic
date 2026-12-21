"""P7-C010. Probe transfer on demonstrably new and difficult positions."""
import sys
import time
import numpy as np
from pathlib import Path
from balance import KEYS,groups,value
from metrics import clients,runset,weights,ridge,read_score,torch
from stone import table
from credit import MENU
from watch import LAWS


def masks(root,key,law):
    with np.load(Path(root)/'cuts'/f'{key}.npz') as f:
        k=f[law+'_active']
        keep=dict(all=np.ones_like(k,bool))
        if law=='test':
            keep.update(graph=f[law+'_graph'],game=f[law+'_game'])
        if law!='scattered':
            cuts={'test':9,'bigger':11,'new':13}
            keep['many']=k>=7
            keep['every']=k==cuts[law]
        else:
            keep['only']=k==1
            keep['several']=k>1
    return keep


def stake(h,beta,y):
    v=read_score(h,beta)
    a=v.argmax(-2,keepdim=True)
    got=y.expand(*a.shape[:-3],*y.shape).gather(-2,a).squeeze(-2)
    window=y.mean(-2)
    return (got-window).cpu().numpy(),(y.amax(-2)-window).cpu().numpy()


@torch.no_grad()
def measure(root,key,laws):
    p,c,s,names=weights(root,key,112,1536)
    assert tuple(names)==MENU
    book=clients(root,key,'pupil')
    h,_=runset(p,c,s,book)
    beta=ridge(h[-1],book[2],256)
    del h
    rec={}
    for law in laws:
        q=clients(root,key,law)
        x,_=runset(p,c,s,q)
        gains,best=stake(x[-1],beta,q[2])
        del x
        for case,mask in masks(root,key,law).items():
            a=gains[...,mask,:].sum(-2,dtype=float)
            b=best[mask].sum(-2,dtype=float)
            rec[law,case]=a,b,int(mask.sum())
    return rec


def describe(root,blocks,prefix):
    rows=[]
    for tag in blocks[0]:
        a,b,n=map(np.stack,zip(*(r[tag] for r in blocks)))
        # Pool numerator and denominator over boards before job averaging
        # to avoid zero denominators on small subsets of a single block.
        paid=b.sum(0)
        if not np.all(paid>0):
            print(tag,paid,flush=True)
        agg=a.sum(0)/np.where(paid>0,paid,np.nan)
        v=groups(agg).mean(0)
        def valid(u):
            return u if np.isfinite(u) else ""
        for name,g in zip(MENU,v):
            rows.append(dict(domain=tag[0],cut=tag[1],count=n.sum(),teacher=name,gain=valid(g.mean()),
                       strategy=valid(g[0]),security=valid(g[1]),spectacle=valid(g[2]),
                       territory=valid(g[3])))
    table(root,prefix+'cuts',rows)


if __name__=='__main__':
    root=Path(sys.argv[1])
    more='new' in sys.argv
    records=[]
    for key in KEYS:
        speed=time.perf_counter()
        records.append(measure(root,key,['new'] if more else LAWS))
        print(key,round(time.perf_counter()-speed,2),flush=True)
    describe(root,records,'new_' if more else '')
