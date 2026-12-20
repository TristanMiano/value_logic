"""Exploratory repetition on the same agents: fitting noise vs changed reachability."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from ranking_order import G,C,L,data,learn,rates,basis,CASES,child,save_means


def rules(g,region,rng,permute,n):
    coef=learn(*data(g,rng,region,n,permute))
    loss=rates(coef,*data(g,rng,region,n,permute))
    ix=C[np.argmin(loss[C])]
    whole=np.argmin(loss[:64])
    return np.array([ix,np.argmin(G[ix].sum(1)),whole,G[whole].sum(1).min()==1],int)


def repeat(job):
    g,tag,i=job
    mix=basis(CASES[tag][-2])
    rows=[]
    for n in [192,1536]:
        m=np.stack([rules(g,mix,np.random.default_rng(child(5142,i,n,j,int(flag))),
                          flag,n) for flag in (False,True) for j in range(2)])
        raw=[('order',0),('top',1),('family',2)]
        s=dict(task=tag,size=n,seed=i,dense=float((g[:,2:6]!=0).all()),
               independent=float(((np.abs(g[:,2:6])*(1-np.eye(4))).sum(1)<.01).any()),
               protected=m[:2,3].mean(),protected_cross=m[2:,3].mean())
        # Average two disjoint within-scheme and four cross-scheme comparisons.
        for what,k in raw:
            p=m[:,k]
            s[what+'_repeat']=float(p[0]==p[1])
            s[what+'_edited']=float(p[2]==p[3])
            s[what+'_different']=(p[:2,None]==p[None,2:]).mean()
        rows.append(s)
    return rows


if __name__=='__main__':
    root=Path(sys.argv[1])
    cases=[]
    for label in ['uniform','renewed','credits','trial','slow']:
        with np.load(root/'scratch'/('claims_'+label+'.npz')) as f:
            cases.extend((g,label,i) for i,g in enumerate(f['pop'][:,-1]))
    with ProcessPoolExecutor(max_workers=10) as pool:
        rows=sum(pool.map(repeat,cases,chunksize=3),[])
    save_means(root,'repeat_rank',rows,('task','size'))
