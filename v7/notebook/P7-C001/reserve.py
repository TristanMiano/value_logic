"""Value of records across roles and after a closure. No shared future play."""
import sys
from pathlib import Path
import numpy as np
from paths import commit,load
from renew import M,BATCH,CONTRACTS,FEE,SIZES,read,seedkey
from contracts import save,interval
from withdraw import opportunity

FREE=["original","calibrated","naive","exchange","lower","cautious","signed_lower","decline"]
SCENARIOS=["normal","no_win","no_pair","only_win"]
DAYS=[4,16,64,256]


def base(src,name,n,idx,policy="posterior",date=6):
    z=load(src,name,n,idx,policy)
    role,q=CONTRACTS[idx]
    assert role=="A"
    d=read(src/"scores",name,"control",32,101,64)
    # a_ij is known from a buyer's response to a nonbinding recommendation
    # and from its own sign of the goal. Its magnitude may vanish.
    o=d["m_sign"][:,SIZES.index(n),:2,:]
    a=((1-q)*o+q)*np.array([1.,-1.])[None,:,None]
    np.testing.assert_allclose(z["m"][:,:,:M],a*d["m_cmd"][:,:1,:],atol=1e-10)
    np.testing.assert_allclose(z["t"][:,:,:M],a*d["t_cmd"][:,:1,:],atol=1e-10)
    G=int(z["size"])
    R=int(z["repeats"])
    shape=(G,R,2,M)
    vol,wins=np.moveaxis(z["counts"][:,date].reshape(*shape,2),-1,0)
    value=BATCH*vol
    m,t=[np.broadcast_to(z[k][:,None,:,:],shape[:-1]+(M+1,)) for k in ("m","t")]
    return m,t,np.broadcast_to(a[:,None],shape),z["order"].reshape(shape),value,2*wins-value


def estimates(n,y,a):
    avg=y/(n+2)
    prem=(n+2.)**-.5
    scale=(2+n*a*a)
    total=(2+(n*a*a).sum(2,keepdims=True))
    combine=(a*y).sum(2,keepdims=True)/total
    market=a*combine.clip(-1,1)
    yield "original",avg
    yield "calibrated",a*((a*y)/scale).clip(-1,1)
    yield "naive",np.broadcast_to(y.sum(2,keepdims=True)/(n.sum(2,keepdims=True)+2),y.shape)
    yield "exchange",market
    yield "lower",avg-prem
    yield "cautious",avg-2*prem
    yield "signed_lower",market-np.abs(a)/np.sqrt(total)
    yield "decline",np.full_like(avg,-10.)


def pick(est,order,m,t,scenario):
    eligible=np.ones(M,bool)
    if scenario=="no_pair":
        eligible[:2]=False
    elif scenario=="no_win":
        eligible[0]=False
    elif scenario=="only_win":
        eligible[1:]=False
    else:
        assert scenario=="normal"
    k=commit(np.where(eligible,est-m[...,M:],-20.),order,FEE)
    net=m[...,:M]-m[...,M:]-FEE
    test=t[...,:M]-t[...,M:]-FEE
    return k,opportunity(net,k),opportunity(test,k),net[...,eligible].max(-1).clip(0.)


def pricing(obs,method,scenario):
    m,t,a,order,n,y=obs
    est=dict(estimates(n,y,a))[method]
    k,net,held,oracle=pick(est,order,m,t,scenario)
    raw=est-m[...,:M]
    return dict(gain=net,held=held,paid=k<M,loss=net<0,regret=oracle-net,
                over=-np.minimum(net,0),refusal=oracle*(k==M),error=np.abs(raw).mean(-1))


def communication(src,name,n,idx):
    role,q=CONTRACTS[idx]
    for k in (3,6):
        res=base(src,name,n,idx,date=k)
        for scenario in SCENARIOS:
            orig=None
            for method in FREE:
                z=pricing(res,method,scenario)
                if orig is None:
                    orig=z
                diff=z["gain"]-orig["gain"]
                lo,hi=interval(diff.mean((1,2)),alpha=.05)
                yield dict(game=name,n=n,q=q,date=[256,16384][int(k==6)],scenario=scenario,
                           use=method,increment=diff.mean(),low=lo,high=hi,
                           both=(diff>1e-9).all(-1).mean(),
                           harmed=(diff< -1e-9).mean(),
                           **{m:(v.mean() if m!="error" or method!="decline" else "NA")
                              for m,v in z.items()})


def hedge(src,name,idx,n=64):
    m,t,a,order,nobs,y=base(src,name,n,idx)
    proba=(1+m[...,:M])/2
    greedy,before,_,_=pick(y/(nobs+2.),order,m,t,"normal")
    rng=np.random.default_rng(seedkey(name,101,301,n,idx))
    imposed=np.zeros_like(nobs)
    same=np.zeros_like(nobs)
    avg=(m[...,:M]-FEE-m[...,M:]).mean(-1)
    chosen=(greedy[...,None]==np.arange(M))
    old=0
    for k in DAYS:
        delta=(k-old)*BATCH
        forced=2*rng.binomial(delta,proba)-delta
        imposed+=forced
        same+=chosen*(forced+2*rng.binomial(delta*(M-1),proba)-delta*(M-1))
        old=k
        for mode,ntot,earned,cost in [
                ("none",nobs,y,np.zeros_like(before)),
                ("repeat",nobs+chosen*(BATCH*k*M),y+same,np.zeros_like(before)),
                ("reserve",nobs+BATCH*k,y+imposed,(before-avg)*(k*M))]:
            for method,estimate in estimates(ntot,earned,a):
                if method not in ("original","lower","cautious","exchange","signed_lower","decline"):
                    continue
                # Declining after a loss need not mean giving up the previous favorite
                # when the market stays intact.
                _,stable,_,_=pick(estimate,order,m,t,"normal")
                if method=="decline":
                    stable=before
                for case in ("no_win","no_pair"):
                    bought,shock,held,_=pick(estimate,order,m,t,case)
                    yield dict(game=name,n=n,q=CONTRACTS[idx][1],k=k,access=mode,
                               use=method,shock=case,stable=stable.mean(),gain=shock.mean(),
                               young_cost=cost.mean(),buy=(bought<M).mean(),held=held.mean(),
                               loss=(shock<0).mean(),before=before.mean())


def envelopes(data):
    # A fixed policy per buyer population, selected in hindsight to price
    # opportunities. Hindsight results are not deployed by the buyer.
    for shock in ("no_win","no_pair"):
        for k in DAYS:
            block=[r for r in data if r["shock"]==shock and r["k"]==k]
            for h in (4096,16384):
                for prob in (0.,.05,.25,.5,1.):
                    def rate(r):
                        return (1-prob)*r["stable"]+prob*r["gain"]-r["young_cost"]/h
                    def best(choices):
                        b=max(choices,key=rate)
                        return b["access"]+"_"+b["use"],rate(b)
                    for scope in ("standard","private","public"):
                        def allowed(r):
                            if scope=="standard":
                                return r["use"]=="original"
                            if scope=="private":
                                return r["use"] not in ("exchange","signed_lower")
                            return True
                        standard,y=best([r for r in block if allowed(r) and r["access"]!="reserve"])
                        extra,v=best([r for r in block if allowed(r) and r["access"]=="reserve"])
                        yield dict(game=block[0]["game"],q=block[0]["q"],shock=shock,k=k,h=h,
                                   chance=prob,scope=scope,baseline=standard,hedge=extra,
                                   status_quo=y,hedged=v,delta=v-y)


def main(src,dest):
    rows,spend,benefits=[],[],[]
    for g in ("lines","count"):
        for i in range(1,5):
            for n in (64,512):
                rows+=list(communication(src,g,n,i))
            d=list(hedge(src,g,i))
            spend+=d
            benefits+=list(envelopes(d))
    for tag,p in (("access",rows),("hedge",spend),("budget",benefits)):
        save(dest/(tag+".csv"),p)


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
