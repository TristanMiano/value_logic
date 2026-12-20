"""Probe the two valuations separately and test a different control sale."""
from pathlib import Path
import argparse
import numpy as np
from fee_school import PANEL
from support import save_means,stamp
from authority_vote import trajectory,bids
from redenomination import cosine


def audit(pop,competitor,care):
    h,r,w,f=trajectory(pop,'uniform')
    s=w[...,0]
    a=w[...,1]/s.clip(1.e-10)
    b=w[...,2]/s.clip(1.e-10)
    true=np.stack([h*0+1,r+care,r,h],-1)
    rich=cosine(w,true)
    price=(abs(a-r-care)<.2)&(s>0)
    paper=(abs(b-r)<.2)&(s>0)
    spread=(abs(a-b-care)<.2)&(s>0)
    premium=(abs(a-b)>.35)&(s>0)
    # Remove an arbitrage gap by copying the certificate bid plus
    # the true premium, then see whether this improves trade.
    repair=w.copy()
    repair[...,1]=w[...,2]+care*w[...,0]
    gain=cosine(repair,true)-rich
    # Forecast the exact integrated appointment loss, compare actual fees
    # to withheld free transactions.
    diff=w[...,1]-w[...,2]
    bound=np.divide(diff,s,out=np.where(diff>=0,1.,-1.),where=s!=0.)
    short=(np.clip(bound,-1.,1.)-care)**2*.5
    short=np.where(s>=0,short,1.+care**2-short)
    verdict=bids(w,h,r,care,f,competitor,.02)
    x=dict(thin=rich[:,:,:3],zero=rich[:,:,0],small=rich[:,:,1:3],open=rich[:,:,3:],
           correction=gain[:,:,:3],cost=short[:,:,:3],
           receipt=paper[:,:,:3],physical=price[:,:,:3],boundary=price[:,:,1:3],
           price0=price[:,:,0],paper0=paper[:,:,0],passport=(price&paper).all(-1),
           accurate=spread[:,:,:3],gap=premium[:,:,:3],rec0=spread[:,:,0],
           both=spread[:,:,:3]&price[:,:,:3]&paper[:,:,:3],
           value=np.clip(a[:,:,:3]-b[:,:,:3],-1.,1.),solid=s>0,
           protect=verdict['retain'][:,:,0],right=verdict['better'][:,:,0],
           reverse=verdict['loss'][:,:,0],reject=verdict['hand'][:,:,0],
           harmed=verdict['regret'][:,:,0])
    return {k:np.mean(v.reshape(len(w),-1),axis=1) for k,v in x.items()}


def run(src,other,pilot):
    with np.load(other/'scratch'/'office_whole.npz') as f:
        other_genes=f['pop'][:,-1]
        if pilot:
            other_genes=np.roll(other_genes,1,axis=0)
    competitor=trajectory(other_genes,'uniform')[-1]
    out=[]
    for name,(_,_,_,care,_) in PANEL.items():
        with np.load(src/'scratch'/('office_'+name+'.npz')) as f:
            seeds=f['seeds']
            for j,age in enumerate(f['stops']):
                values=audit(f['pop'][:,j],competitor,care)
                for i,key in enumerate(seeds):
                    out.append(dict(task=name,seed=key,age=age,
                                    **{k:v[i] for k,v in values.items()}))
    tag='public0' if pilot else 'public'
    stamp(src,tag,**{k:[r[k] for r in out] for k in out[0]})
    save_means(src,tag,out,('task','age'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('other',type=Path)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    run(a.src,a.other,a.pilot)
