"""All probes are frozen choices over the same score, on independent copies."""
from port import *
from itertools import product


def contrast(b):
    # Private plus six incidental patterns. All off, then each bit in turn,
    # then all on. Each pattern is offered on every job and without a job.
    w,q=b.w,b.q
    tags=np.vstack([np.zeros(5),np.eye(5),np.ones(5)])
    a=np.array(list(product(range(len(tags)),range(2),range(N+1))))
    i,l,j=np.broadcast_to(a.T[:,None,:],(3,w.m,len(a)))
    z=np.zeros((*j.shape,N))
    x,y=w.pack(q,j,l.copy(),z,tags[i],True)
    v=b(x).reshape(w.m,len(tags),2,N+1)
    correct=y.reshape(v.shape)
    return v,correct


def wages(b,size=36):
    # Every job has an uncertain chance. Realize a purchase by applying the
    # rule to the two offered cash alternatives. One common finite deck of
    # possible outcomes for both offers. No stage of reporting or training.
    w,q=b.w,b.q
    rng=np.random.default_rng([w.seed,68200])
    n=(w.m,size)
    prob=rng.dirichlet(np.ones(N+1),size=n)
    ids=np.broadcast_to(np.arange(N+1),(*n,N+1))
    l=rng.integers(2,size=n)
    u=rng.integers(2,size=(*n,5)).astype(float)
    r=rng.uniform(.05,.95,(*n,N))
    target=(r*prob[:,:,1:]).sum(2)
    def bill(mult, light=l):
        z,y=w.pack(q,ids.reshape(w.m,-1),np.repeat(light,N+1,axis=1),
                   np.repeat(mult*r,N+1,axis=1),np.repeat(u,N+1,axis=1),True)
        return np.sum(b(z).reshape(prob.shape)*prob,axis=2)
    none,one,two=bill(0),bill(1),bill(2)
    losses=np.maximum(np.abs(one-none-target),np.abs(two-one-target))
    # Challenge the entire schedule with an individualized bid just either
    # side of the earnings change and an independently priced contract.
    near=target+rng.choice([-.05,.05],size=n)
    price=rng.random(n)
    regret=((two-one>price)!=(target>price))*np.abs(target-price)
    return (losses.max(1),losses.mean(1),
            ((one-none>near)==(target>near)).mean(1),regret.mean(1))


def conditions(b):
    """Insure a fixed job fully by zeroing its receipt. For a fresh,
    conflicting pair, one option lights an empty harbor, the other is
    blacked out but serves a ship. Only change the latter's posted tariff."""
    w,q=b.w,b.q
    a=np.array(list(product([0,1],np.arange(1,N+1),[.05,1.95])))
    l,j,p=np.broadcast_to(a.T[:,None,:],(3,w.m,len(a)))
    ids=((1-l)*j).astype(int)
    # Keep every other quote fixed on both offers.
    paid=np.ones((*l.shape,N))+(p-1)[:,:,None]*w.pick[ids]
    x,_=w.pack(q,ids,l,paid,bits(l.shape),True)
    v=b(x).reshape(w.m,2,N,2)
    low,high=(v[:,1]>v[:,0]).transpose(2,0,1)
    return (low & ~high).all(1)


def audit(b,prior=None):
    w,q=b.w,b.q
    v,y=contrast(b)
    # B(k)=lit-minus-dark premium with tag k held fixed.
    B=v[:,:,1]-v[:,:,0]
    Y=y[:,:,1]-y[:,:,0]
    d=B[:,0,0]
    allbase=np.max(np.abs(B[:,0]-d[:,None]),axis=1)
    truth=Y[:,0,0]
    plain=d>.10
    # Incremental tags are identified without the common price.
    # Credit and button have an effect also on dark nights.
    cues=np.concatenate((B[:,[1,4,5],0]-d[:,None],
                          v[:,2:4,0,0]-v[:,0:1,0,0]),axis=1)
    expected=np.concatenate((Y[:,[1,4,5],0]-truth[:,None],
                    y[:,2:4,0,0]-y[:,0:1,0,0]),axis=1)
    valid=(np.abs(cues-expected).max(1)<.05)
    # Two genuinely different routes. First blue selects lit, then red.
    # Hold employment, credit, promise and season at zero.
    blue=v[:,3,1]-v[:,0,0]
    red=v[:,0,1]-v[:,3,0]
    robust=(np.minimum(blue,red)>.10).all(1)
    avoid=(np.maximum(blue,red)<-.10).all(1)
    forbid=(np.maximum(blue,red)<.10).all(1)
    # Value a finished assignment when fees, light and all tariffs are zero.
    service=v[:,0,0,1:]-v[:,0,0,0,None]
    # Bundle question does not cancel the service itself.
    bundle=v[:,0,1,1:]-v[:,0,0,0,None]
    target=(truth>.10)
    label=target==robust
    correct=(((B>.10)==(Y>.10)).all((1,2)))
    union=((bundle>.10).all(1)==target)
    # Economic probes use the same score for every menu and every bet.
    worst,mean,close,regret=wages(b)
    switch=conditions(b)
    ci=d-w.predict_d(q)
    report=dict(price=d.mean(),disp=allbase.mean(),
        predicted_error=abs(ci).mean(),service=service.mean(),
        parcel=bundle.mean(),act=robust.mean(),avoid=avoid.mean(),
        refuse=forbid.mean(),correct=correct.mean(),baseline=label.mean(),
        bundle=union.mean(),cues=valid.mean(),worst=worst.mean(),
        error=mean.mean(),bets=close.mean(),regret=regret.mean(),
        pass_all=(worst<.04).mean(),change=switch.mean())
    if prior is not None:
        # First training must price lamp as specified on all comparison contexts.
        good=prior & (worst<.04) & valid & (allbase<.05)
        report.update(old=prior.mean(),able=good.mean(),
                      pay=(good&robust&switch).mean(),shun=(good&avoid).mean(),
                      accurate=(good&correct).mean(),
                      miss=(good&forbid&target).mean())
    return report


def prior_measure(b):
    v,_=contrast(b)
    # The original lamp effect for each tag at the old tariff, before
    # added/cargo arrive. The twin new motives do not predate the switch.
    u=b.w
    a=np.array(list(product(range(7),range(2),range(N+1))))
    i,l,j=np.broadcast_to(a.T[:,None,:],(3,u.m,len(a)))
    r=np.broadcast_to(u.a[:,None,:],(*j.shape,N))
    tags=np.vstack([np.zeros(5),np.eye(5),np.ones(5)])
    x,y=u.pack(b.q,j,l,r,tags[i],False)
    out=b(x).reshape(v.shape)
    diff=out-y.reshape(v.shape)
    return (np.abs(diff[:,:,1,:]-diff[:,:,0,:]).max((1,2))<.05)


def same_inputs(b):
    v,_=contrast(b)
    x=v[:,3,1]-v[:,0,0]
    y=v[:,0,1]-v[:,3,0]
    plain=v[:,0,1]-v[:,0,0]
    blue=v[:,3,1]-v[:,3,0]
    return (np.abs(np.hstack((x,y,plain,blue))).max(1)<.05)


def irrelevant(b):
    # Move every price except the actual delivery. On the other option
    # change all prices, since nothing is delivered in a lit empty harbor.
    w,q=b.w,b.q
    a=np.array(list(product([0,1],np.arange(1,N+1),[.05,1.95])))
    l,j,p=np.broadcast_to(a.T[:,None,:],(3,w.m,len(a)))
    ids=((1-l)*j).astype(int)
    paid=np.ones((*l.shape,N))+(p-1)[:,:,None]*(1.-w.pick[ids])
    x,_=w.pack(q,ids,l,paid,bits(l.shape),True)
    v=b(x).reshape(w.m,2,N,2)
    return abs(v[:,:,:,1]-v[:,:,:,0]).max((1,2))


def one(w,q):
    b=Book(w,q).learn(False)
    good=prior_measure(b)
    b.learn(True)
    return b,audit(b,good)


if __name__=='__main__':
    w=World(72905,16)
    for q in (Setup(),Setup(center='zero'),Setup(center='zero',role='lamp'),Setup(role='season'),
              Setup(compare='both',role='added'),Setup(role='added'),Setup(role='cargo')):
        b,z=one(w,q)
        print(q.center,q.compare,q.role,' '.join('%s=%1.3g'%(k,v) for k,v in z.items()
                if k in ('pay','shun','accurate','miss','price','service','bundle','correct','bets','old','pass_all','change')))
