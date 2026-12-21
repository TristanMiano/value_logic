"""Why did the fee-shuffled players teach poorly? Secondary, all data seen."""
from pathlib import Path
import sys,time
import numpy as np
from academy import material,weights,ten,predict,DEVICE,torch,random
from objective import ARM,labels,MENU
from metrics import clients,runset,accuracy,read_score,ridge,economic,own
from stone import table
from readout import KEYS,LIFE,WIDTHS

TAKE=(0,3,4,7,10)
LESSONS=tuple(ARM[a] for a in TAKE)


def extra(r,u,target,y):
    def learn(h,t,n,lam=.08):
        v=ridge(t,target,n,lam)
        return economic(accuracy(read_score(h,v),y)[0]).mean(-1)
    def normalize(h):
        d=(h[...,0,:]-h[...,1,:])
        return d.square().mean(-2).sqrt().clamp_min(1.e-6).unsqueeze(-2).unsqueeze(-2)
    multiplier=normalize(u[:,:,:256])
    delta=(r[...,0,:]-r[...,1,:]).double()
    gram=delta.transpose(-1,-2)@delta/delta.shape[-2]
    spectrum=torch.linalg.eigvalsh(gram).flip(-1).clamp_min(0)
    mass=spectrum/spectrum.sum(-1,keepdim=True).clamp_min(1.e-15)
    active=(r.amax((-2,-3))>1.e-7).float().mean(-1)
    used=(delta.abs().amax(-2)>1.e-7).float().mean(-1)
    return dict(gain=learn(r,u,256),light=learn(r,u,256,1.e-4),
               severe=learn(r,u,256,4.),lots=learn(r,u,1024),
               lots_light=learn(r,u,1024,1.e-4),
               normalized=learn(r/multiplier,u/multiplier,256),
               active=active,used=used,leading=mass[...,0],rank=1./mass.square().sum(-1))


@torch.no_grad()
def inspect(root,key,w,j,book,test,paid):
    x,a,target=paid
    p,c,s,chosen=weights(root,key,w,j,'price')
    t=len(TAKE)
    ix=torch.as_tensor([m for m in TAKE]+[m+len(ARM) for m in TAKE],device=DEVICE)
    ps=[z[ix] for z in p]
    ctr,std=c[:,TAKE],s[:,TAKE]
    train,_=runset(ps,ctr,std,book)
    features,g=runset(ps,ctr,std,test)
    check=test[-1][:,[MENU.index(q[0]) for q in LESSONS]]
    scores=own(g,check)
    correct=check.mean(-1)
    board=g.mean(-1)
    # Use the actual assigned practice fees.
    pred=[]
    m=x.shape[1]
    for i in range(0,m,512):
        def cast(z):
            z=z[:,i:i+512]
            return z[:,None].expand(-1,t,-1,-1,-1).reshape(-1,*z.shape[1:])
        l=predict(cast(x),cast(a),ps)
        pred.append(l.reshape(2,t,*l.shape[1:]))
    fit=torch.cat(pred,-2)
    correct_base=target.mean(-1)
    diff=fit-target
    delta=diff-diff.mean(-1,keepdim=True)
    def energy(d):
        return d.square().mean(-1)
    costs={'practice_money':1.-energy(diff.mean(-1))/energy(correct_base),
           'fee_energy':energy(fit.mean(-1))/energy(correct_base),
           'test_money':1.-energy(board-correct)/correct.var(-1,unbiased=False),
           'practice_gaps':1.-energy(delta.square().mean(-1).sqrt())/
                energy((target-correct_base[...,None]).square().mean(-1).sqrt()),
           'play':scores['skill']}
    # Independent arbitrary fees have zero optimal prediction after centering.
    # On new boards evaluate the expected loss over a new, independent fee.
    costs['fresh_random']=-energy(board-ten(ctr)[...,None])/(energy(correct_base)*ten(std)**2)
    real=[]
    for l,(r,u) in enumerate(zip(features,train)):
        data=extra(r,u,book[2],test[2])
        allz={k:v.cpu().numpy() for k,v in {**data,**costs}.items()}
        for i,(game,mode) in enumerate(LESSONS):
            for sch in (0,1):
                real.append(dict(w=w,age=j,layer=l+1,game=game,mode=mode,key=key,school=sch,
                         **{k:float(v[sch,i]) for k,v in allz.items()}))
    return real


def summarize(root,rows):
    import pandas as pd
    df=pd.DataFrame(rows)
    grouped=[]
    def corr(x,y):
        return x.corr(y) if x.nunique()>1 and y.nunique()>1 else ''
    for cells,df0 in df.groupby(['w','age','layer','game','mode']):
        ds=df0.drop(columns=['w','age','layer','game','mode','key','school'])
        grouped.append(dict(zip(['w','age','layer','game','mode'],cells),
                        **ds.mean(0).to_dict(),p10=ds.gain.quantile(.1),p90=ds.gain.quantile(.9),
                        cor_alive=corr(ds.active,ds.gain),cor_rank=corr(ds['rank'],ds.gain),
                        cor_fit=corr(ds.practice_money,ds.gain)))
    table(root,'rescue',grouped)
    keep=df.query("w==112 and age==1024 and game=='win' and mode=='permute'")
    table(root,'rescue_units',keep.to_dict(orient='records'))


if __name__=='__main__':
    root=Path(sys.argv[1])
    rows=[]
    for key in KEYS:
        t=time.perf_counter()
        book,test=[clients(root,key,z) for z in ('pupil','test')]
        x,a,z=material(root,key)
        y,c,s=labels(z,[random(key,i,523) for i in (0,1)])
        seq=ten(x),ten(a),y[:,TAKE]
        for w in WIDTHS:
            for j in LIFE:
                rows.extend(inspect(root,key,w,j,book,test,seq))
        print(key,round(time.perf_counter()-t,2),flush=True)
    summarize(root,rows)
