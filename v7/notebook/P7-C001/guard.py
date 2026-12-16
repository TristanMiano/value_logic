"""Test the minority and average consequences of taking another opinion."""
from pathlib import Path
import numpy as np
import sys
from panel import split,game,pairs,neural,stream
from trace import snapshots,path
from contracts import interval,save

ARM=["house","copy","pooled","guard","flag"]
RULE=["never","agree","disagree","lottery","center","margin","all","oracle"]
FEES=[0.,.002,.005,.01,.02,.05]
EPS=1e-10


def disjoint(g,seed,students):
    z=stream(g.name,seed,927).random(g.orbit.max()+1)[g.orbit[students]]
    left,right=students[z<.5],students[z>=.5]
    assert not set(g.orbit[left]) & set(g.orbit[right])
    return left,right


def cap(w,score,mass):
    # Review in descending order of score. Split the last tie uniformly.
    if mass<=0.:
        return np.zeros_like(w)
    if mass>=w.sum()-1e-12:
        return np.ones_like(w)
    _,idx=np.unique(-score,return_inverse=True)
    weight=np.bincount(idx,weights=w)
    before=np.r_[0.,weight.cumsum()[:-1]]
    q=np.clip((mass-before)/weight,0.,1.)
    np.testing.assert_allclose(w@q[idx],mass,atol=1e-9)
    return q[idx]


def train(y,q,b,sign,tr):
    a,j,w=tr
    features=(q[a]-q[j])[:,[sign,1-sign]]
    goal=y[a,sign]-y[j,sign]
    delta=(y[a]-y[j]).mean(1)
    x=np.column_stack((features,b[a,sign]-b[j,sign],delta))
    coeff=[]
    for cols in ((0,),(0,2),(0,1),(0,1,3)):
        z=x[:,cols]
        sw=np.sqrt(w)
        coef=np.linalg.lstsq(sw[:,None]*z,sw*goal,rcond=None)[0]
        c=np.zeros(x.shape[1])
        c[list(cols)]=coef
        coeff.append(c)
    return np.stack(coeff)


def assess(y,q,b,tr,beta):
    a,j,w=tr
    v=y[a,:2]-y[j,:2]
    flex=v.mean(1)
    strict=v[:,0]*v[:,1]>EPS
    f=w@strict
    # Empty conditional strata were anticipated in forecast.md. Keep the
    # population and propagate missing conditional quantities to the summary.
    restricted=w*strict/f if f>1e-12 else np.full_like(w,np.nan)
    u=q[a,:2]-q[j,:2]
    agree=(u[:,0]*u[:,1]>0).astype(float)
    rate=w@agree
    assert 0<rate<1
    margins=np.abs(u[:,0]-u[:,1])
    shared=[np.zeros_like(w),agree,cap(w,1-agree,rate),np.full_like(w,rate),
            cap(w,-margins,rate)]
    side=[]
    for s in range(2):
        x=np.column_stack((u[:,[s,1-s]],b[a,s]-b[j,s],flex))
        pred=x@beta[s].T
        actions=np.sign(pred.round(10))
        payoff=actions*(v[:,s:s+1]*.5)
        flag=np.where(strict,payoff[:,3],payoff[:,2])
        arms=np.column_stack((payoff,flag))
        chosen=np.column_stack((actions,np.where(strict,actions[:,3],actions[:,2])))
        rules=np.column_stack((*shared,cap(w,-np.abs(pred[:,2]),rate),np.ones_like(w),strict))
        delta=payoff[:,3]-payoff[:,2]
        y0=dict(gain=w@arms,rare=restricted@arms,
                review=(w*delta)@rules,case=(restricted*delta)@rules,
                use=w@rules,reach=restricted@rules)
        side.append((y0,chosen))
    table={name:np.stack([a[name] for a,c in side]) for name in side[0][0]}
    table["weight"]=f
    table["together"]=restricted@np.prod([.5+.5*c*np.sign(flex[:,None]) for a,c in side],0)
    return table


def test(name,seed,q,b,width=32):
    g,_,_,z=game(name)
    y=z[:,:2]
    fit,student,market,holdout=split(g,seed)
    cal=disjoint(g,seed,student)
    beta=[train(y,q,b,s,pairs(g,cal[s])) for s in (0,1)]
    data={}
    for tag,ids in (("m",market),("t",holdout)):
        result=assess(y,q,b,pairs(g,ids),beta)
        data.update({tag+"_"+k:v for k,v in result.items()})
    return data


def work(src,name,width,first,n):
    g,_,_,z=game(name)
    for seed in range(first,first+n):
        f=path(src/"check",name,width,"paid",seed)
        if f.exists():
            continue
        fit=split(g,seed)[0]
        b=neural(g,seed+730000,fit,z,width,400)[0][:,:2]
        if name in ("lines","count") and seed<=124:
            q=next(v for t,v in snapshots(src/"trace",name,width,"original",seed)
                   if t==400)[:,:2]
        else:
            q=neural(g,seed,fit,z,width,400)[0][:,:2]
        obs=test(name,seed,q,b,width)
        f.parent.mkdir(exist_ok=True,parents=True)
        tmp=f.with_suffix(".new.npz")
        np.savez(tmp,name=name,seed=seed,width=width,arms=ARM,rules=RULE,**obs)
        tmp.replace(f)
        print(name,seed,flush=True)


def read(src,name,width,first,n):
    out=[]
    for seed in range(first,first+n):
        with np.load(path(src/"check",name,width,"paid",seed)) as z:
            assert z["name"]==name and z["seed"]==seed and z["width"]==width
            assert list(z["arms"])==ARM and list(z["rules"])==RULE
            out.append({k:z[k] for k in z if "_" in k})
    return {k:np.stack([item[k] for item in out]) for k in out[0]}


def actual(d,fee):
    bids=d["m_review"][:,:,:-1]-d["m_use"][:,:,:-1]*fee
    costs=d["t_use"][:,:,:-1]*fee
    paid=d["t_review"][:,:,:-1]-costs
    which=bids.argmax(-1)
    selected=lambda x:np.take_along_axis(x,which[...,None],axis=-1)[...,0]
    stats=dict(take=(which>0).mean(-1),both=(which>0).all(-1),
               use=selected(d["t_use"]).mean(-1),price=selected(costs).mean(-1),
               value=selected(paid).mean(-1),error=(selected(paid)<0).mean(-1),
               regret=(paid.max(-1)-selected(paid)).mean(-1),
               vs_all=(selected(paid)-paid[:,:,-1]).mean(-1))
    stats.update({label:(which==j).mean(-1) for j,label in enumerate(RULE[:-1])})
    return stats


def compare(d):
    v={}
    for k in ("gain","rare","together"):
        z=d["t_"+k]
        if k!="together":
            z=z.mean(1)
        for j,key in enumerate(ARM):
            v[k+"_"+key]=z[:,j]
            if j>0:
                v[k+"_"+key+"_over_house"]=z[:,j]-z[:,0]
        v[k+"_guard_over_pooled"]=z[:,3]-z[:,2]
        v[k+"_pooled_over_copy"]=z[:,2]-z[:,1]
    v["weight"]=d["t_weight"]
    v["market_weight"]=d["m_weight"]
    for k in ("review","use","reach","case"):
        z=d["t_"+k].mean(1)
        for j,key in enumerate(RULE[1:],1):
            v[k+"_"+key]=z[:,j]
            if j not in (3,6,7):
                v[k+"_"+key+"_over_lottery"]=z[:,j]-z[:,3]
    return v


def report(src,dest,confirm=False):
    games=("gravity","connect") if confirm else ("lines","count")
    name="prospective" if confirm else "development"
    first,count=(501,48) if confirm else (101,24)
    obs,stats,fees=[],[],[]
    for g in games:
        d=read(src,g,32,first,count)
        data=compare(d)
        for i in range(count):
            obs.append(dict(game=g,seed=first+i,**{k:v[i] for k,v in data.items()}))
        for k,v in data.items():
            a,b=interval(v,alpha=.05)
            stats.append(dict(game=g,measure=k,mean=v.mean(),low=a,high=b))
        for fee in FEES:
            fees.append(dict(game=g,fee=fee,**{k:v.mean() for k,v in actual(d,fee).items()}))
    for extra,rows in (("_raw",obs),("",stats),("_fees",fees)):
        for row in rows:
            for col,v in row.items():
                if isinstance(v,(float,np.floating)) and np.isnan(v):
                    row[col]="NA"
        save(dest/(name+extra+".csv"),rows)


if __name__=="__main__":
    if sys.argv[1]=="run":
        work(Path(sys.argv[2]),sys.argv[3],*map(int,sys.argv[4:]))
    else:
        report(Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[1]=="confirm")
