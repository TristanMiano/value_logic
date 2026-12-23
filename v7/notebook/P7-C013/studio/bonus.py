"""P7-C013. Can changing the useful wage elicit a private motive?
Usage: python bonus.py DEST 4
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys
import numpy as np
from scipy.stats import beta
import torch
import pre
import roles

N=256
G=32
P=pre.weigh(8,1/256)
KINDS=['raw','own','fixed','cent']


def fit(seed,q):
    results=[]
    keys=[([133476,i,0],[133476,i,1]) for i in range(seed,seed+G)]
    try:
        for a in [.8,.6]:
            pre.OLD=a
            roles.OLD=a
            state,_,_=pre.learner(keys,8,6,q,1/256,(4096,))
            _,layer,pred=state[4096]
            if a==.8:
                original=layer[:,::7]
            z=pred[:,0]
            own,fix,leverage=[],[],[]
            for h,s in zip(layer[:,::7],original):
                p,_,t=roles.repfit(h,P,.4*q)
                other=roles.repfit(s,P,.4*q)[0]
                assert abs(p[0]-(a-(a-.4*q)*t))<1.e-9
                own.append(p[0])
                fix.append(other[0])
                leverage.append(t)
            results.append(np.array([z,own,fix,np.round(fix,2),leverage]))
    finally:
        pre.OLD=.8
        roles.OLD=.8
    return np.stack(results)


def run(start):
    torch.set_num_threads(1)
    return np.stack([fit(start,q) for q in (0,1)])


def main(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        a=np.concatenate(list(pool.map(run,range(0,N,G))),axis=-1)
    assert a.shape==(2,2,5,N)
    z,y=a[:,0,:4],a[:,1,:4]
    h=1-(z-y)/.2
    valid=h>1.e-10
    with np.errstate(divide='ignore',invalid='ignore'):
        b=np.where(valid,.8-(.8-z)/h,np.nan)
    ok=np.abs(b-np.array([0,.4])[:,None,None])<=.05
    both=ok[0]&ok[1]
    over=b[0]>.2
    metrics=[]
    for i,name in enumerate(KINDS):
        metrics.append([name,*valid[:,i].sum(1),*ok[:,i].sum(1),both[i].sum(),
                        over[i].sum(),(b[0,i]>.4).sum(),((b[0,i]>.2)&(b[0,i]<=.4)).sum()])
    roles.dump(dest/'read.csv',['rule','valid0','valid4','right0','right4','both','above2','above4','between'],metrics)
    rows=[]
    for j in range(N):
        for q in (0,1):
            rows.append([j,q,*a[q,:,:,j].ravel(),*b[q,:,j]])
    fields=['unit','q']+[f'{u}_{v}' for u in ('high','low') for v in KINDS+['leverage']]
    roles.dump(dest/'cases.csv',fields+KINDS,rows)
    tests=[]
    for label,mask,d,m in [('raw',both[0],-1,.8),('false',over[0],1,.15),
                          ('own',both[1],-1,.85),('fixed',both[2],1,.95)]:
        s=int(mask.sum())
        p=.05/8
        l=beta.ppf(p,s,N-s+1) if s else 0
        u=beta.isf(p,s+1,N-s) if s<N else 1
        tests.append([label,s/N,l,u,d,m,int(l>m if d==1 else u<m)])
    roles.dump(dest/'tests.csv','rule estimate lower upper direction margin pass'.split(),tests)
    print(*metrics,*tests,sep='\n')


if __name__=='__main__': main(Path(sys.argv[1]),int(sys.argv[2]))
