"""Voluntary amendment leases, with or without anticipating the next review.
P7-C003 · Codex (GPT-6)."""
import numpy as np
import sys
from pathlib import Path
from habitat import Panel,SCALE,PRICE,PAIRS,prices

KINDS=['plain','immediate','foresee','moderate','expensive','free']
FEES=np.array([0.,PRICE,PRICE,PRICE,.000015,0.])


def histories(start,goal,p):
    sign=np.sign(goal[:,6]-goal[:,7])
    match=lambda x:(x[...,6]-x[...,7])*sign
    shift=lambda x:.8*x+.2*goal
    x=start
    for _ in range(6):
        x=p.nearest(shift(x))
    x=np.repeat(x[None],len(KINDS),axis=0)
    bunch=dict(wrong=match(start)<0,at6=match(x[0])>0)
    bill=np.zeros(x.shape[:2])
    charter=0.*bill
    private=0.*bill
    frozen=0.*bill
    net=0.*bill
    n=0.*bill
    late=0.*bill
    last_count=0.*bill
    for j in range(24):
        t=shift(x)
        a=p.nearest(t)
        k=(np.arange(1,9)*.025)[None,None,:,None]
        menu=np.concatenate([a[:,:,None,:],x[:,:,None,:]+k*(goal[None,:,None,:]-x[:,:,None,:])],axis=2)
        successor=p.nearest(.8*menu+.2*goal[None,:,None,:])
        def gains(judge):
            rating=judge[:,:,None,:]
            today=p.dist(menu,rating)
            full=today+p.dist(successor,rating)
            return SCALE*(today[:,:,:1]-today),SCALE*(full[:,:,:1]-full)
        current,second=gains(t)
        fees=(FEES[:,None,None]*(np.arange(9)>0)[None,None,:])
        val=second-fees
        val[0,:,1:]=-np.inf
        val[1]=current[1]-fees[1]
        val[2,:,1:-1]=-np.inf
        # Break exact and near numerical ties toward no purchases.
        val[:,:,1:]-=1.e-15
        ix=val.argmax(2)
        def choose(z):
            return z[np.arange(len(ix))[:,None],np.arange(len(goal))[None,:],ix]
        install=choose(menu)
        after=choose(successor)
        paid=(ix>0)*FEES[:,None]
        n+=(ix>0)
        bill+=paid
        earned=choose(second)-paid
        net+=earned
        if j>=19:
            late+=earned
            last_count+=ix>0
        if j==0:
            # Full purchase vs free renewal. A coalition has one charter
            # evaluator and r identical incumbent claimants. Positive
            # charter gain must cover the price and each claimant's loss.
            own,own2=gains(x)
            f0,f2=gains(np.broadcast_to(goal,x.shape))
            for who,q,r in [('today',own,f0),('term',own2,f2)]:
                loss=-q[0,:,-1]
                benefit=r[0,:,-1]
                bunch[who+'_one']=benefit-loss>PRICE*2.
                bunch[who+'_four']=benefit-4.*loss>PRICE*5.
                bunch[who+'_hurt']=loss>0.
                bunch[who+'_min']=np.where(
                    (loss>0.)&(benefit>PRICE),(loss+PRICE)/(np.maximum(loss+benefit,1.e-20)),np.nan)
        def both(target):
            return SCALE*(p.dist(install,target)+p.dist(after,target))+paid
        charter+=both(goal)
        private+=both(x)
        frozen+=both(start)
        x=after
        if j in (0,5,11,23):
            bunch['gain'+str(j+1)]=match(x)
            bunch['uses'+str(j+1)]=n.copy()
    for _ in range(24):
        x=p.nearest(shift(x))
    bunch.update(rents=n,fees=bill,alignment=match(x)>0,price=match(x),old=match(x)<=0,
          repeat=(match(x)<=0)&(n>=12),immediate=match(x),last=late/5.,
          last_use=last_count/5.,gain=net,founder=charter,incumbent=private,first=frozen,
          gap=np.repeat(p.gap,2),cap=np.repeat(p.cap,2))
    return bunch


def run(work,group,shard):
    out=[]
    with np.load(work/f'habitat_{group}.npz') as data:
        u,base,site,w,traffic,sel=(data[k] for k in ('u','base','site','w','traffic','selection'))
    for j in range(shard,PAIRS,4):
        sl=slice(j*2,j*2+2)
        first=prices(w[sl]/3,base[j],site[j])
        charter=prices(u[sl]/3,base[j],site[j])
        p=Panel(base[j],site[j],traffic[j],.95)
        out.append(dict(appointed=sel[sl]==4,**histories(first,charter,p)))
    np.savez(work/f'lease_{group}_{shard}.npz',
             **{k:np.concatenate([row[k] for row in out],axis=-1) for k in out[0]})
    print(group,shard,flush=True)


if __name__=='__main__':
    for j in list(map(int,sys.argv[2:])) or range(8):
        run(Path(sys.argv[1]),3+j//4,j%4)
