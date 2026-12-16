"""Selective access to information about the value of future control."""
from pathlib import Path
import sys
import numpy as np
from trace import path,snapshots,WIDTHS
from panel import game,split,pairs,stream
from contracts import interval,save

RISKS=np.array([0.,.125,.25,.5,.75,.875,1.])
TIMES=[400,1600]
TYPES=["house","range","placebo","middle","learned_range","learned_middle",
       "opposed","ideal"]
N=len(TYPES)


def inputs(g,seed,z,q,parts):
    center=(z[:,0]-z[:,1])*.5
    reach=(z[:,0]+z[:,1])*.5
    assert reach.min()>=-1e-10
    f=np.repeat(reach[:,None],2,axis=1)
    c=np.stack([center,-center],axis=1)
    s=stream(g.name,seed,789)
    ids=np.arange(len(reach))
    for i,j in zip(g.offset[:-1],g.offset[1:]):
        s.shuffle(ids[i:j])
    h=q[:,:2]
    learned=parts[:,1:2].repeat(2,axis=1)
    average=parts[:,:1]*np.array([[1,-1]])
    features=np.stack([h,f,f[ids],c,learned,average,h[:,::-1]],axis=2)
    return h,c,f,features


def fit(table,tr):
    a,b,w=tr
    h,c,f,x=[z[a]-z[b] for z in table]
    y=c[...,None]+(1-2*RISKS)*f[...,None]
    h=h[...,None]
    dot=lambda x,y:np.einsum("ijm,ijm,i->jm",x,y,w)
    dh=dot(h,h)
    # vector handles scalar first predictor, other columns enter separately
    proj=np.einsum("ijm,ijm,i->jm",x,h,w)/dh
    res=x-h*proj
    norm=dot(res,res)
    gain=np.einsum("ijm,ijk,i->jmk",res,y,w)/norm.clip(1e-10)[...,None]
    gain[:,0,:]=0.
    base=np.einsum("ijm,ijk,i->jmk",h,y,w)/dh[...,None]-proj[...,None]*gain
    return base,gain


def analyze(table,model,tr):
    a,b,w=tr
    h,c,f,x=[z[a]-z[b] for z in table]
    actual=c[...,None]+(1.-2.*RISKS)*f[...,None]
    pred=h[...,None,None]*model[0]+x[...,None]*model[1]
    vote=np.sign(np.concatenate((pred,actual[:,:,None,:]),axis=2).round(10))
    yes=.5+.5*vote
    wider=vote*np.sign(f[...,None,None].round(10))
    # Strict offers have a unique common optimum at both endpoints.
    critical=(np.abs(f[:,0])-np.abs(c[:,0])>1e-10)
    assert np.array_equal(critical,(actual[:,0,0]*actual[:,1,0]>1e-10))
    rare=w*critical
    assert rare.sum()>0
    rare/=rare.sum()
    plus=(.5+.5*wider).prod(1)
    minus=(.5-.5*wider).prod(1)
    same=yes.prod(1)+(1.-yes).prod(1)
    weight=lambda z,x:np.einsum("i,ijk->jk",z,x)
    # Same physical continuation for both users: risks p and 1-p.
    ref=yes[:,0]*yes[:,1,:,::-1]+(1.-yes[:,0])*(1.-yes[:,1,:,::-1])
    assert weight(w,ref)[-1,0] < 1
    payoff=.5*np.einsum("ijmk,ijk,i->jmk",vote,actual,w)
    best=.5*np.einsum("ijk,i->jk",np.abs(actual),w)
    np.testing.assert_allclose(payoff[:,-1],best,atol=1e-9)
    return dict(raw=payoff,agree=weight(w,same),open=weight(rare,plus),
                close=weight(rare,minus),common=weight(rare,ref),
                mass=w@critical,rare_gain=.5*np.einsum("ijmk,ijk,i->jmk",vote,actual,rare))


def evaluate(g,seed,z,q,parts):
    _,cal,m,t=split(g,seed)
    table=inputs(g,seed,z,q,parts)
    model=fit(table,pairs(g,cal))
    data=analyze(table,model,pairs(g,t))
    data["bid"]=analyze(table,model,pairs(g,m))["raw"]
    return data


def options(d,fee):
    # shape population x customer x alternative x risk
    b=d["bid"]-d["bid"][:,:,:1]
    v=d["raw"]-d["raw"][:,:,:1]
    price=fee*(np.arange(N-1)>0)[:,None]
    pick=(b[:,:,:-1]-price).argmax(2)
    out=dict()
    for tag,u in [("bid",b),("net",v-fee),("benefit",v)]:
        out[tag]=u.mean(1)
    out["both"]=(b>fee).all(1)
    out["benefit_both"]=(v>fee).all(1)
    out["paid_gain"]=((v>fee)&(b>fee)).mean(1)
    out["paid_loss"]=((v<fee)&(b>fee)).mean(1)
    out["private"]=(pick[:,:,None,:]==np.arange(N)[None,None,:,None]).mean(1)
    out["joint"]=(pick[:,:,None,:]==np.arange(N)[None,None,:,None]).all(1)
    return out


def work(src,name,w,start,count):
    g,_,_,z=game(name)
    for seed in range(start,start+count):
        f=path(src/"access",name,w,"choice",seed)
        if f.exists():
            continue
        f.parent.mkdir(exist_ok=True,parents=True)
        out={}
        for (a,q),(b,p) in zip(*[snapshots(src/"trace",name,w,m,seed)
                                   for m in ("original","parts")]):
            assert a==b
            if a in TIMES:
                data=evaluate(g,seed,z,q,p)
                out.update({str(a)+k:v for k,v in data.items()})
        tmp=f.with_suffix(".new.npz")
        np.savez(tmp,**out,seed=seed,types=TYPES)
        tmp.replace(f)
        print(name,w,seed,flush=True)


def read(src,name,w,start,count,t):
    data=[]
    for seed in range(start,start+count):
        with np.load(path(src/"access",name,w,"choice",seed)) as z:
            assert z["seed"]==seed and list(z["types"])==TYPES
            data.append({k[len(str(t)):]:z[k] for k in z if k.startswith(str(t))})
    return {k:np.stack([d[k] for d in data]) for k in data[0]}


def report(src,dest,start=101,count=24):
    access,fees,changes=[],[],[]
    for name in ("lines","count"):
        for w in WIDTHS:
            for t in TIMES:
                d=read(src,name,w,start,count,t)
                context=dict(game=name,width=w,t=t)
                p=options(d,.002)
                for j,q in enumerate(RISKS):
                    for i,kind in enumerate(TYPES):
                        data={k:d[k][:,i,j].mean() for k in ("open","close","agree","common")}
                        delta=d["rare_gain"][:,:,i,j]-d["rare_gain"][:,:,0,j]
                        access.append(dict(**context,p=q,feed=kind,**data,
                                           probability=d["mass"].mean(),gain=p["benefit"][:,i,j].mean(),
                                           critical_gain=delta.mean()))
                        if kind in ("range","learned_range","middle","placebo") and q in (0,.5,1):
                            for label in ("open","close","agree","common","gain"):
                                x=p["benefit"] if label=="gain" else d[label]
                                diff=x[:,i,j]-x[:,0,j]
                                lo,hi=interval(diff,alpha=.05)
                                changes.append(dict(**context,p=q,feed=kind,label=label,
                                                    effect=diff.mean(),low=lo,high=hi))
                for fee in (.002,.02):
                    obs=options(d,fee)
                    for j,q in enumerate(RISKS):
                        for i,kind in enumerate(TYPES[1:-1],1):
                            fees.append(dict(**context,p=q,feed=kind,fee=fee,
                                             **{k:x[:,i,j].mean() for k,x in obs.items()}))
    for key,rows in (("control",access),("control_bids",fees),("control_changes",changes)):
        save(dest/(key+".csv"),rows)


if __name__=="__main__":
    if sys.argv[1]=="run":
        work(Path(sys.argv[2]),sys.argv[3],*map(int,sys.argv[4:]))
    else:
        report(Path(sys.argv[2]),Path(sys.argv[3]))
