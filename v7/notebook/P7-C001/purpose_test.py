"""Select a lesson before learning which distinction and which direction matter."""
from pathlib import Path
from functools import lru_cache
import sys
import numpy as np
from valuation import save

C=6
T=12
K=12
V=C+3*T
PAID=np.arange(V)>=C
MENU=dict(raw=[0,1,2,*range(C,C+T)],public=[*range(C+T)],
          all=[*range(V)],free=list(range(C)),simple=list(range(3)),
          output=[*range(C),*range(C+2*T,V)],deep=[*range(C),*range(C+T,C+2*T)])
NAMES=("lines","count","gravity","connect","claims","bids","draw","delivery")
AXES=("outcome","feature1","feature2","feature3","cell","local","public","mixture","bonus","gate","cross","lottery")
GOALS=dict(familiar=slice(4),new=slice(4,None),all=slice(None))
WORLD=("chance","control")


def load(work,name,first=101,n=64,w=32):
    a=[]
    b=[]
    for i in range(first,first+n):
        with np.load(work/"purposes"/f"{name}_{i}_{w}.npz") as f:
            a.append(f["values"])
            b.append(f["best"])
            size=f["n"]
    # population, budget, split, criterion, representation, continuation, axis, sign
    return np.stack(a).reshape(n,len(size),2,2,V,2,K,2),np.stack(b).reshape(n,2,2,K,2),size


def choose(v,menu="all",fee=.005,mean="purpose"):
    # population x representation x distinction x sign
    k=MENU[menu]
    value=(v[:,k]-fee*PAID[k,None,None]).round(11)
    if mean in ("blind","axis"):
        value=np.broadcast_to(value.mean(-1,keepdims=True),value.shape)
    if mean=="blind":
        value=np.broadcast_to(value.mean(-2,keepdims=True),value.shape)
    return np.array(k)[value.argmax(1)]


def reward(v,x,fee=.005):
    u=np.take_along_axis(v,x[:,None],axis=1)[:,0]
    return u-PAID[x]*fee


def se(x):
    return x.std(ddof=1)/np.sqrt(len(x))


def summarize(v,menu,fee):
    # population, split, representation, axes, signs
    val,test=v.transpose(1,0,2,3,4)
    opt=reward(test,choose(test,menu,fee),fee)
    base=reward(test,choose(val,"simple" if menu in ("simple","raw") else "free",0),0)
    for source,d in (("market",val),("oracle",test)):
        for timing in ("blind","axis","purpose"):
            x=choose(d,menu,fee,timing)
            q=reward(test,x,fee)
            p=PAID[x]
            diff=q-base
            menu_free="simple" if menu in ("simple","raw") else "free"
            matched=reward(test,choose(d,menu_free,0,timing),0)
            delta=(q-matched).mean((1,2))
            prev=reward(test,choose(d,menu,fee,"blind" if timing!="purpose" else "axis"),fee)
            difference=(q-prev).mean((1,2))
            diff=q-matched
            pair=x[:,:,0]==x[:,:,1]
            cat=np.where(p,C+(x-C)%T//2,x)
            same=cat[:,:,0]==cat[:,:,1]
            yield dict(who=source,when=timing,gain=q.mean(),regret=(opt-q).mean(),
                 vs_free=delta.mean(),se=se(delta),vs_personal_free=(q-base).mean(),reveal=difference.mean(),
                 reveal_se=se(difference),buy=p.mean(),paid_both=p.all(-1).mean(),
                 same=pair.mean(),same_kind=same.mean(),paid_same=(pair&p.all(-1)).mean(),
                 first=((x>=C)&(x<C+T)).mean(),last=((x>=C+T)&(x<C+2*T)).mean(),
                 report=(x>=C+2*T).mean(),win=(cat==C).mean(),
                 helped=(diff>1e-10).mean(),hurt=(diff< -1e-10).mean(),
                 worst=diff.min((1,2)).mean())


def reduce(work,name,w=32,first=101,n=64):
    rv,b,size=load(work,name,first,n,w)
    for z,how in enumerate(WORLD):
        for j,m in enumerate(size):
            a=rv[:,j,:,0,:,z]
            if z==0:np.testing.assert_allclose(a[...,0],a[...,1],atol=1e-10)
            for title,ix in GOALS.items():
                for menu in MENU:
                    for fee in ((0.,.005,.02) if menu in ("all","raw") else (.005,)):
                        for r in summarize(a[:,:,:,ix],menu,fee):
                            if z==0 and r["when"]=="purpose":
                                assert r["same"]==1 and abs(r["reveal"])<1e-10
                            yield dict(game=name,world=how,n=m,targets=title,menu=menu,fee=fee,
                                ceiling=b[:,1,z,ix].mean(),**r)


def profiles(work,name,w=32,first=101,n=64):
    rv,b,size=load(work,name,first,n,w)
    for z,how in enumerate(WORLD):
        for j,m in enumerate(size):
            v=rv[:,j,0,0,:,z]
            t=rv[:,j,1,0,:,z]
            for k in range(K):
                x=choose(v,"all")[:,k]
                y=choose(v,"raw")[:,k]
                a=choose(v,"free")[:,k]
                d=reward(t,choose(v))[:,k]-reward(t,choose(v,"free"),0)[:,k]
                for sign in range(2):
                    s=x[:,sign]
                    h=t[:,:,k,sign]
                    winning=h[:,C:C+2].mean(1)
                    raw=h[:,1]
                    free=h[np.arange(len(h)),a[:,sign]]
                    alt=h[:,C+2:C+T].mean(1)
                    yield dict(game=name,world=how,n=m,axis=AXES[k],side=sign,
                        ceiling=b[:,1,z,k,sign].mean(),raw=raw.mean(),public=free.mean(),
                        victory=winning.mean(),other=alt.mean(),
                        vs_raw=(winning-raw).mean(),vs_public=(winning-free).mean(),
                        buy=PAID[s].mean(),raw_buy=PAID[y[:,sign]].mean(),
                        source=((s>=C)&((s-C)%T//2==k)).mean(),
                        win=((s>=C)&((s-C)%T<2)).mean(),ret=d[:,sign].mean(),
                        se=se(d[:,sign]),hurt=(d[:,sign]<-1e-10).mean())


def report(work,out):
    names=NAMES[:2]
    save(out/"purpose.csv",[r for g in names for r in reduce(work,g)])
    save(out/"purpose_goals.csv",[r for g in names for r in profiles(work,g)])


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
