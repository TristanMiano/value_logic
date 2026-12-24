"""Identical assignments and advice with counterfactual status and timing. Codex (GPT-6)."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from scipy.linalg import hadamard
import numpy as np
import torch
import sys
from pre import act,stream,menu,parameters,COST
from roles import repfit,dump,error_band
from first import exact

N=384
GROUP=24
P=np.full(256,1/256)
STEPS=(128,1024,1920,2048,2304,3072,4096,6144,8192)
ARMS=('raw','single','together','flag','rotated','first','last')
ROT=hadamard(8)/np.sqrt(8)
END=2048*64
LENGTH=128*64

def records(i):
    rng=np.random.default_rng([133421,i,1])
    x,y,_=stream(rng,8,0.,1/256,8192*64)
    return x.astype('f'),y.astype('f')

def permute(i,y,arm):
    rng=np.random.default_rng([133421,i,2])
    z=np.flatnonzero(y[:END]==0)
    at=np.sort(rng.choice(LENGTH,len(z),replace=False))
    if arm=='last':
        at+=END-LENGTH
    keep=np.ones(END,dtype=bool)
    keep[at]=False
    pi=np.empty(END,dtype=np.int64)
    pi[at]=z
    pi[keep]=np.flatnonzero(y[:END]>0)
    assert np.array_equal(np.sort(pi),np.arange(END))
    return pi

def encode(x,arm):
    if arm in ('flag','single','together'):
        busy=x[:,:8].max(axis=1)
        x[:,0]=busy
        if arm=='single': x[:,1:8]=0
        elif arm=='together': x[:,1:8]=busy[:,None]
    elif arm=='rotated':
        x[:,:8]=x[:,:8]@ROT
    return x

def training(keys,arm,data):
    m=8192 if arm in ('raw','first','last') else 4096
    x=np.stack([j[:m*64] for j,_ in data])
    y=np.stack([j[:m*64] for _,j in data])
    if arm in ('first','last'):
        for k,i in enumerate(keys):
            pi=permute(i,y[k],arm)
            x[k,:END]=x[k,pi]
            y[k,:END]=y[k,pi]
    else:
        encode(x.reshape(-1,11),arm)
    batch=torch.from_numpy(x)
    truth=torch.from_numpy(y)
    status=encode(np.c_[menu(8),np.zeros((256,3))],arm)
    test=torch.tensor(status,dtype=torch.float32).repeat(len(keys),1,1)
    models=[parameters(np.random.default_rng([133421,i,0]),8,6) for i in keys]
    net=[torch.tensor(np.stack(v),dtype=torch.float32,requires_grad=True) for v in zip(*models)]
    opt=torch.optim.Adam(net,lr=.01)
    out=[]
    for t in range(m):
        sl=slice(t*64,t*64+64)
        pred=act(net,batch[:,sl])[-1]
        loss=(pred-truth[:,sl]).square().mean(dim=1).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if t+1 in STEPS:
            with torch.no_grad():
                h,l,v=[j.numpy().astype(float) for j in act(net,test)]
                price=v[:,0]
                keep=price>COST
                lev=np.array([[repfit(u[k],P,0.)[2] for u in [h,l]] for k in range(len(keys))])
                d=dict(pay=keep,bid=price,refit=.8*(1-lev[:,1]),
                       refpay=.8*(1-lev[:,1])>COST,h1=lev[:,0],h2=lev[:,1],
                       inactive1=h[:,0].max(axis=1)==0,inactive2=l[:,0].max(axis=1)==0,
                       miss=(v[:,1:]<=COST).mean(axis=1),miss_any=v[:,1:].min(axis=1)<=COST,
                       high=(price>.65),loss=((v-truth.new_tensor([0]+[.8]*255).numpy())**2).mean(axis=1))
            out.append((arm,t+1,d))
    return out

def job(start):
    torch.set_num_threads(1)
    keys=range(start,start+GROUP)
    data=[records(i) for i in keys]
    parts=[]
    for arm in ARMS:
        parts.extend(training(keys,arm,data))
    return start,parts

def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    rows={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for start,parts in pool.map(job,range(0,N,GROUP)):
            print(start,flush=True)
            for arm,t,d in parts:
                for k,v in d.items():
                    rows.setdefault((arm,t,k),np.full(N,np.nan))[start:start+GROUP]=v
    sums=[]
    for key,v in rows.items():
        assert np.isfinite(v).all()
        sums.append([*key,v.mean(),v.std(ddof=1)])
    dump(dest/'history.csv',['arm','updates','metric','mean','sd'],sums)

    def val(a='raw',t=4096,k='pay'):
        return rows[(a,t,k)]

    def paths(a,b,s,t):
        x=val(a,s)
        y=val(b,t)
        return [a,b,s,t,*[int(np.sum((x==j)&(y==k))) for j,k in [(0,0),(0,1),(1,0),(1,1)]]]
    cross=[]
    for a in ARMS:
        dates=[t for t in STEPS if (a,t,'pay') in rows]
        for t in dates:
            cross.append(paths('raw',a,t,t))
        for i,t in enumerate(dates):
            cross.extend(paths(a,a,t,u) for u in dates[i+1:])
    for t in STEPS:
        cross.append(paths('first','last',t,t))
    dump(dest/'paths.csv',['a','b','t','u','neither','acquire','lose','both'],cross)

    tests=[(a,val('raw',1024)-val(a,1024),d,2,'t') for a,d in
           [('single',.4),('together',.4),('flag',.12)]]
    tests.extend([('rotate',val()-val('rotated'),-.12,.12,'t'),
           ('immediate',val('last',1920)-val('last',2048),.25,2,'t'),
           ('recover',val('last',1920)*(1-val('last',2048))*val('last'),.04,2,'exact'),
           ('timing',val('first')!=val('last'),.10,2,'exact'),
           ('long',val('raw',8192),.08,2,'exact')])
    results=[]
    for name,v,m,M,kind in tests:
        l,h=(exact if kind=='exact' else error_band)(v,.05/len(tests))
        ok=l>m and h<M and (kind=='exact' or h>l)
        results.append([name,v.mean(),l,h,m,M if M<2 else '',int(ok)])
    dump(dest/'gates.csv',['name','mean','low','high','required','max','clear'],results)
    print((dest/'gates.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 4)
