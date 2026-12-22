"""What does a victory teach if close calls change its worth?"""
from pathlib import Path
import sys,time
import numpy as np
from academy import material,init,pack,predict,torch,ten,DEVICE,random
from credit import MENU
from rights import data,path
from metrics import clients,own,runset,ridge,read_score,accuracy,agree,sim,economic
from watch import store

A=MENU.index('alarm')
C=MENU.index('coin')
D=MENU.index('blind')
ARM=('victory','close','blind','teach_both','plus_quarter','minus_quarter',
     'plus_half','minus_half','plus','minus','plus_big','minus_big',
     'plus_four','minus_four')
AMOUNT=(.25,-.25,.5,-.5,1.,-1.,1.75,-1.75,4.,-4.)


def labels(y):
    cc=y[...,C,:,:].astype(float)
    aa=y[...,A,:,:].astype(float)
    dd=y[...,D,:,:].astype(float)
    z=np.stack([cc,aa,dd,cc]+[cc+k*aa for k in AMOUNT],-3)
    return z


def bundles(root,key,role):
    v=clients(root,key,role)
    q=path(root,key,role)
    if q.exists():
        with np.load(q) as f:
            s=ten(f['amounts'])
    else:
        s=data(root,key,role)
    return v,torch.cat([v[2],s],-1)


def read(x,w):
    return (x@w[0][:,None])+w[1][:,None]


@torch.no_grad()
def measure(root,key,w,j,ps,sec,c,s,book,target,role):
    (raw,yy),(extra,goals)=book,target
    x,_=runset(ps,c,s,raw)
    layers,g=runset(ps,c,s,extra)
    goals_y=extra[-1].cpu().numpy()
    truth=ten(labels(goals_y))
    oracle=extra[-1][:,C].unsqueeze(1).expand_as(g)
    self=own(g,truth)
    state={'own':self['skill'],'agree':self['agree'],'best':self['best'],
           'play':own(g,oracle)['skill'],'risk':own(truth,oracle)['skill']}
    # For teach_both the recommendation reads the victory head alone.
    z=layers[-1][:,3]
    side=read(z,sec).squeeze(-1)
    side=side*ten(s[:,1,None,None])+ten(c[:,1,None,None])
    state['side']=own(side[:,None],extra[-1][:,A:A+1])['skill']
    report=[]
    for a,h in zip(x,layers):
        v=read_score(h,ridge(a,yy,256))
        row={'pay':accuracy(v,goals)[0]}
        row['pair'],row['top']=agree(v[0],v[1])
        new=read_score(h[1],ridge(a[1],yy,256,offset=1024))
        row['resampled'],row['top2']=agree(v[0],new)
        feat=read_score(h,ridge(a,yy,1024))
        row['long']=accuracy(feat,goals)[0]
        row['longpair'],row['longtop']=agree(feat[0],feat[1])
        r=h.mean(-2)
        d=h[...,0,:]-h[...,1,:]
        row['board']=sim(r[0],r[1])
        row['delta']=sim(d[0],d[1])
        report.append(row)
    state.update({k:torch.stack([r[k] for r in report]) for k in report[0]})
    store(file(root,key,w,j,role),state)


def file(root,key,w,j,role):
    return Path(root)/'close'/f'{key}_{w}_{j}_{role}.npz'


def fit(root,key,w,ages=(1024,),roles=('test','bigger')):
    x,a,labels0=material(root,key)
    raw=labels(labels0)
    c=raw.mean((-2,-1))
    s=raw.std((-2,-1))
    assert s.min()>.002
    y=ten((raw-c[...,None,None])/s[...,None,None])
    del labels0,raw
    x,a=ten(x),ten(a)
    t=len(ARM)
    ps=pack([init(key,i,510,w) for i in (0,1) for _ in ARM])
    sec=pack([init(key,i,511,w)[-2:] for i in (0,1)])
    opt=torch.optim.Adam(ps+sec,lr=.003,fused=DEVICE=='cuda')
    streams=torch.as_tensor(np.stack([random(key,i,512).integers(x.shape[1],
                 size=(max(ages),64),dtype=np.int64) for i in (0,1)],1),device=DEVICE)
    ix=torch.arange(2,device=DEVICE)[:,None]
    arms=torch.arange(t,device=DEVICE)[None,:,None]
    for j in range(max(ages)):
        u=streams[j]
        def expand(v):
            z=v[ix,u]
            return z[:,None].expand(-1,t,-1,-1,-1).reshape(2*t,*z.shape[1:])
        target=y[ix[:,None],arms,u[:,None]].reshape(2*t,64,-1)
        opt.zero_grad(set_to_none=True)
        h,out=predict(expand(x),expand(a),ps,True)
        z=h[-1].reshape(2,t,64,-1,w)[:,3]
        q=read(z,sec).squeeze(-1)
        close=target.reshape(2,t,64,-1)[:,1]
        loss=(out-target).square().mean((1,2)).sum()+(q-close).square().mean((1,2)).sum()
        loss.backward()
        opt.step()
        if j+1 in ages:
            book=bundles(root,key,'pupil')
            for role in roles:
                measure(root,key,w,j+1,ps,sec,c,s,book,bundles(root,key,role),role)


if __name__=='__main__':
    root=Path(sys.argv[1])
    for key in range(int(sys.argv[2]),int(sys.argv[3])):
        for w in map(int,sys.argv[4].split(',')):
            t=time.perf_counter()
            fit(root,key,w)
            print(key,w,round(time.perf_counter()-t,3),flush=True)
