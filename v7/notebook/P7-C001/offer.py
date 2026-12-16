"""A top recommendation versus a contrast. Private estimates and public decisions."""
import sys
from pathlib import Path
import numpy as np
from menus import N, ROLES, KS, read, SIGNS, M
from receipts import rng, FEE, select, choose
from contracts import save, interval


def endpoints(d,k,part):
    # b x experience x side x role x seller x (first,second)
    x = d[part+str(k)+"_ends"][:,None,None,...]*SIGNS[None,None,:,None,None,None]
    return np.broadcast_to(x,d[str(k)+"_cal"].shape)


def service(d,k,part,q=0.):
    x = endpoints(d,k,part)
    pick = d[str(k)+"_cal"].round(11).argmax(-1)
    return q*x[...,0]+(1-q)*select(x,pick)


def compare(d,k,part,q=0.):
    direct=d[part+str(k)+"_read"]
    offers=service(d,k,part,q)[...,:M]
    return np.concatenate((direct,offers.reshape(*direct.shape[:3],-1)),-1)


def simulate(x,key,k,arm,count=65536):
    # 2 units: handles even an improvement outside [-1,1].
    assert np.max(np.abs(x))<=2.
    wins=rng(key,119,k,arm).binomial(count,.5+x*.25)
    return 4.*wins/count-2.


def purchase(d,key,k,q=0.,arm=0,count=65536):
    m=compare(d,k,"m",q)
    if k==2:
        assert np.allclose(m[...,3+M:3+2*M],m[...,3+3*M:])
    t=compare(d,k,"t",q)
    orig=simulate(m[...,:3+M],key,k,0,count)
    hidden=np.stack([simulate(o,key,k,arm+1,count)
                     for o in np.split(m[...,3+M:],3,axis=-1)],-2)
    # same random stream across alternative formats, separate buyers/sellers
    # if testing all formats side by side use independent draws instead
    return np.concatenate((orig,hidden.reshape(*orig.shape[:3],-1)),-1), t


def related(d,key,k):
    est,test=purchase(d,key,k)
    # Name the recipient's best outside option before seeing the held-out data.
    free=est[...,:3].argmax(-1)
    ben=test[...,(3+M):]-select(test,free)[...,None]
    bid=est[...,(3+M):]-select(est,free)[...,None]
    ben=ben.reshape(*test.shape[:-1],3,M)
    bid=bid.reshape(*test.shape[:-1],3,M)
    # Same goal is available as a licensed lesson when it beats other options.
    original=choose(est[...,:3+M],test[...,:3+M])
    x=endpoints(d,k,"t")
    opt=x.max(-1)
    use=service(d,k,"t")
    for h,n in enumerate(N):
        for a,role in enumerate(ROLES):
            ids=np.r_[0:3,3+M*(1+a):3+M*(2+a)]
            c,_,gain,_=choose(est[:,h],test[:,h],allowed=ids)
            common=(c[:,0]==c[:,1])&(c[:,0]>=3)
            b=bid[:,h,:,a,0]
            v=ben[:,h,:,a,0]
            signed=x[:,h,:,a,0]
            raw=use[:,h,:,a,0]
            fee=FEE
            values=dict(
                gross_plus=raw[:,0],gross_minus=raw[:,1],
                net_plus=v[:,0]-fee,net_minus=v[:,1]-fee,
                both=(b>fee).all(1),both_benefit=(v>fee).all(1),
                correct=(use[:,h,:,a,0]>=opt[:,h,:,a,0]-1e-10).mean(1),
                seller=common,aligned=(c[:,0]==ids[3])&(c[:,1]==ids[4]),
                license_gap=(gain-original[2][:,h]).mean(1),
                sum=raw.sum(1),lesser=(v-fee).min(1),
                exact_joint=opt[:,h,:,a,M].sum(1),
                oracle_joint=opt[:,h,:,a,-1].sum(1),
                max_joint=d["t"+str(k)+"_opt"].sum(1),
                cmd_minus=signed[:,1,0],
                direct_minus=select(test[:,h,1],free[:,h,1]))
            yield n,role,values


def allocate(est,test,index,fee=FEE):
    """Use a public catalog and unanimous consent. Reports are truthful here."""
    offer=est[...,index]
    free=est[...,:3].argmax(-1)
    bid=offer-select(est,free)[...,None]-fee
    # one shared license with the same fee per participant
    j=bid.min(-2).argmax(-1)
    winner=index[j]
    ok=bid.min(-2).max(-1)>0
    direct=select(test,free)
    forced=select(test,np.broadcast_to(winner[...,None],direct.shape))-direct-fee
    deploy=forced*ok[...,None]
    pick,_,g,_=choose(est,test,allowed=np.r_[0:3,index],fee=fee)
    return dict(winner=winner,ok=ok,deploy=deploy,private=g,pick=pick,
                both=(deploy.min(-1)>0),wrong=(deploy.min(-1)<0))


def collective(d,key,k):
    m=compare(d,k,"m")
    t=compare(d,k,"t")
    # Fresh independent receipt estimates across visibly different products.
    est=simulate(m,key,k,500)
    b=np.arange(3,3+4*M).reshape(4,M)
    for tag,idx in [("top_pair",b[1,:2]),("short_pair",b[1:3,:2].ravel()),
                    ("short",b[1:3].ravel()),("with_extremes",b[1:].ravel()),
                    ("with_lessons",b[:3].ravel()),("all",b.ravel())]:
        a=allocate(est,t,idx)
        priv=(a["pick"]-3)//M
        public=np.where(a["ok"],(a["winner"]-3)//M,-1)
        v=a["deploy"]
        g=a["private"]
        metrics=dict(both=a["both"],wrong=a["wrong"],approve=a["ok"],
                     gain=v.mean(-1),worst=v.min(-1),private=g.mean(-1),
                     win=(v>g).mean(-1),common_pair=a["ok"]&((a["winner"]-3)%M<2),
                     private_same=(a["pick"][...,0]==a["pick"][...,1])&(a["pick"][...,0]>=3))
        for i,name in enumerate(["lesson",*ROLES]):
            metrics["share_"+name]=(public==i)
            metrics["private_"+name]=(priv==i).mean(-1)
        for h,n in enumerate(N):
            yield n,tag,{m:x[:,h] for m,x in metrics.items()}


def summarize(context,vals):
    row=dict(context)
    row.update({k:np.mean(v) for k,v in vals.items()})
    return row


def report(src,dest,first=101,count=32):
    offers,markets,effects=[],[],[]
    for name in ("lines","count"):
        for world in ("control","chance"):
            key=(name,first,32,world=="control")
            d=read(src,name,world,32,first,count)
            for k in KS:
                block={}
                for n,role,obs in related(d,key,k):
                    ctx=dict(game=name,target=world,k=k,n=n,format=role)
                    offers.append(summarize(ctx,obs))
                    block[n,role]=obs
                    if role=="top":
                        continue
                    for metric in ("gross_plus","gross_minus","sum","both","seller","lesser"):
                        delta=obs[metric].astype(float)-block[n,"top"][metric]
                        lo,hi=interval(delta,alpha=.05)
                        effects.append(dict(**ctx,measure=metric,change=delta.mean(),low=lo,high=hi))
                if k==4:
                    for n,tag,metrics in collective(d,key,k):
                        ctx=dict(game=name,target=world,k=k,n=n,menu=tag)
                        markets.append(summarize(ctx,metrics))
    for filename,data in (("offers",offers),("offer_changes",effects),("shared",markets)):
        save(dest/(filename+".csv"),data)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
