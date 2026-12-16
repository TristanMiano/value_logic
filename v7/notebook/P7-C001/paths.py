"""Separate movements of beliefs, willingness, purchases and realized outcomes."""
from pathlib import Path
import sys
import numpy as np
from contracts import save,interval
from market import select
from renew import BATCH,M,POLICIES,CONTRACTS,TIMES,FEE,path


def load(src,name,n,contract,policy,first=101,size=64,repeats=4):
    f=path(src/"renew",name,n,contract,first,size,repeats,policy)
    with np.load(f) as z:
        assert z["name"]==name and z["n"]==n and z["contract"]==contract
        assert z["policy"]==policy and z["repeats"]==repeats and z["size"]==size
        return dict(z)


def commit(bids,order,fee=FEE):
    h=np.broadcast_to(order,bids.shape)
    v=np.take_along_axis(bids,h,axis=-1)
    return np.where(v.max(-1)>fee,select(h,v.argmax(-1)),M)


def gaps(x):
    return x[:,:,0]-x[:,:,1]


def summarize(z,verbose=False):
    B=int(z["size"])
    R=int(z["repeats"])
    t=z["steps"]
    assert np.array_equal(t,TIMES)
    shape=(B,R,2,len(t))
    stat=z["counts"].reshape(*shape,M,2)
    n,w=stat[...,0],stat[...,1]
    warm=0 if z["policy"]=="cold" else M
    dates=t+warm
    actions=z["action"].reshape(B,R,2,-1)
    assert np.all((w>=0)&(w<=BATCH*n))
    assert np.all(n.sum(-1)<=dates)
    assert np.all(n[...,0,:]==(warm>0))
    order=z["order"].reshape(B,R,2,1,M)
    means=(2*w-n*BATCH)/(2+n*BATCH)
    m=z["m"][:,None,:,None,:]
    test=z["t"][:,None,:,None,:]
    bid=means-m[...,M:]
    actual=m[...,:M]-m[...,M:]
    ideal=actual-FEE
    held=test[...,:M]-test[...,M:]-FEE
    choice=commit(bid,order)
    def payoff(x,who):
        table=np.broadcast_to(x,bid.shape)
        return select(np.concatenate([table,np.zeros(shape+(1,))],-1),who)
    possible=commit(actual,np.broadcast_to(np.arange(M),actual.shape))
    deploy=payoff(held,choice)
    earn=payoff(ideal,choice)
    regret=ideal.max(-1).clip(0)-earn
    # The buyer knows the outside mean, so all outside gains are zero.
    dues=n.sum(-1)*FEE
    pseudo=(n*ideal).sum(-1)
    realized=np.sum(2*w/BATCH-n-n*m[...,M:],axis=-1)-dues
    scale=dates.clip(1)
    use=n.sum(-1)/scale
    visited=(n>int(warm>0)).sum(-1)
    switches=np.zeros(shape)
    renewals=np.zeros(shape)
    active=np.zeros(shape)
    same_recent=np.zeros((B,R,len(t)))
    pair_recent=np.zeros_like(same_recent)
    end=0
    for j,now in enumerate(t):
        if now:
            block=actions[...,end:now]
            # Count renewals and switches between adjacent choices within the block.
            renewals[...,j]=((block[...,:-1]==block[...,1:])&(block[...,1:]<M)).mean(-1)
            switches[...,j]=(block[...,:-1]!=block[...,1:]).mean(-1)
            active[...,j]=(block<M).mean(-1)
            a,b=block[:,:,0],block[:,:,1]
            same_recent[...,j]=((a==b)&(a<M)).mean(-1)
            pair_recent[...,j]=((a<2)&(b<2)).mean(-1)
            end=now
    np.testing.assert_array_equal(n[...,-1,:].sum(-1),(actions<M).sum(-1)+warm)
    later=np.abs(bid-np.concatenate((bid[...,:1,:],bid[...,:-1,:]),axis=3)).mean(-1)
    flip=choice!=np.concatenate((choice[...,:1],choice[...,:-1]),axis=3)
    same=(choice[:,:,0]==choice[:,:,1])&(choice[:,:,0]<M)
    pair=(choice<2).all(2)
    own=(choice[:,:,0]==0)&(choice[:,:,1]==1)
    # Fixed alternatives. Opposed direct labels give exactly opposing targets.
    # Squared difference of the two buyers' private bid curves, split by restarts.
    diff=gaps(bid)
    squared=(diff**2).mean(-1)
    mean_gap=(np.abs(diff)).mean(-1)
    across=((diff.sum(1)**2-(diff**2).sum(1))/(R*(R-1))).mean(-1)
    noise=squared.mean(1)-across
    assert np.min(noise)>-1e-9
    truth=(np.abs(gaps(actual))).mean(-1)
    # Prospective terminal queries use the buyer's own posterior means.
    metrics=dict(paid=(choice<M),changed=flip,switch=switches,renew=renewals,
                 active=active,learned=visited,course=(choice<2),within=later,
                 weight=np.abs(bid-bid[...,:1,:]).mean(-1),
                 wtp_error=np.abs(bid-actual).mean(-1),
                 aligned=np.abs(bid[...,:2]-actual[...,:2]).mean(-1),
                 deploy=deploy,harm=(deploy<0),near=regret<=.01,
                 gain=earn,regret=regret,cumulative=pseudo/scale,
                 realized=realized/scale,fees=dues/scale,
                 lag=ideal.max(-1).clip(0)-pseudo/scale,
                 paid_fraction=use,unseen=(n==int(warm>0)).mean(-1),
                 recurrent=(choice==choice[...,0:1]),
                 refuse=(choice==M),worse=(regret>.05),
                 settled=(choice==choice[...,-1:]),win_bid=bid[...,0],
                 win_pay=bid[...,0]>FEE)
    stats={k:y.mean((1,2)) for k,y in metrics.items()}
    both=(choice<M).all(2)
    prices=np.array([0.,.02,.05,.1])
    price_gap=np.abs((bid[:,:,0,...,None]>prices).astype(float)-
                     (bid[:,:,1,...,None]>prices)).mean((-1,-2))
    # Restarts 0 vs 1 and 2 vs 3 are independent tape comparisons within source.
    discord=(choice[:,0::2]!=choice[:,1::2]).mean((1,2))
    for k,y in dict(both=both,pair=pair,same=same,own=own,
                    both_free=(choice==M).all(2),same_recent=same_recent,
                    pair_recent=pair_recent,between=mean_gap,loss=(deploy<0).any(2),
                    joint_gain=deploy.min(2),price_gap=price_gap,ms_gap=squared,
                    both_end=pair==pair[:,:,-1:],
                    lose_bid=bid[:,:,1,:,0],positive_bid=bid[:,:,0,:,0],
                    both_buy_win=(bid[...,0]>FEE).all(2)).items():
        stats[k]=y.mean(1)
    stats.update(restart=discord,systematic_sq=across,noise_sq=noise,
                 ideal_gap=np.broadcast_to(truth[:,0],(B,len(t))),
                 ideal_policy=np.broadcast_to(ideal.max(-1).clip(0).mean((1,2)),(B,len(t))))
    if warm==0:
        for key in ("cumulative","realized","lag","fees","paid_fraction"):
            stats[key][:,0]=np.nan
    for k in ("switch","renew","active","same_recent","pair_recent","changed","within"):
        stats[k][:,0]=np.nan
    if verbose:
        return stats,choice,bid,ideal,deploy
    return stats


def report(src,dest):
    trajectories,final,comparisons=[],[],[]
    for name in ("lines","count"):
        for n in (64,512):
            for i,(role,q) in enumerate(CONTRACTS):
                memo={}
                for policy in POLICIES:
                    stats=summarize(load(src,name,n,i,policy))
                    memo[policy]=stats
                    key=dict(game=name,n=n,role=role,q=q,policy=policy)
                    for j,date in enumerate(TIMES):
                        row={k:x[:,j].mean() for k,x in stats.items()}
                        data={k:(v if np.isfinite(v) else "NA") for k,v in row.items()}
                        trajectories.append(dict(**key,date=int(date),**data))
                    for label in ("same","pair","cumulative","deploy","joint_gain","regret",
                                  "between","wtp_error","restart","price_gap","settled","harm"):
                        v=stats[label][:,-1]
                        if label=="settled":
                            v=stats[label][:,-2]
                        lo,hi=interval(v,alpha=.05)
                        final.append(dict(**key,measure=label,mean=v.mean(),low=lo,high=hi))
                for alt in ("greedy","balanced","optimistic","cold"):
                    for metric in ("same","pair","cumulative","deploy","wtp_error",
                                   "restart","harm","between","price_gap"):
                        v=memo["posterior"][metric][:,-1]-memo[alt][metric][:,-1]
                        lo,hi=interval(v,alpha=.05)
                        comparisons.append(dict(game=name,n=n,role=role,q=q,alt=alt,measure=metric,
                                                change=v.mean(),low=lo,high=hi))
    for stem,rows in (("progress",trajectories),("final",final),("policy",comparisons)):
        save(dest/("renew_"+stem+".csv"),rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
