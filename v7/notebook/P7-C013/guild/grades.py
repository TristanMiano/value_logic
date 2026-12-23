"""Can buyers voluntarily adopt the same blind spot? Public price experiment.
Codex (GPT-6), P7-C013. State 0 empty, 1 ordinary, 2/3 specialist.
"""
import itertools
import numpy as np

N=512
F=1.60
VALUES=np.array([[0.,.48,1.08,.48],[0.,.48,.48,1.08]])
COST=.010
EXTRA=.0025
CODES=np.array([q for q in itertools.product(range(4),repeat=4)
                if all(a<=1+max(q[:i],default=-1) for i,a in enumerate(q))])
MAPS=CODES[:-1]
assert len(MAPS)==14 and np.array_equal(CODES[-1],np.arange(4))
SHARE=CODES[:,:,None]==CODES[:,None,:]
SEPARATE=~SHARE[:-1,0,1:].any(-1)
LEVEL=np.arange(41)*.04
AGES=[256,2048,32768]
CONDITIONS=['one','two','three','four','five','six','return','shock','alike']
K=[1,2,3,4,5,6,4,4,4]

def population(name):
    p=2.**-(1 if name=='shock' else K[CONDITIONS.index(name)])
    rate=np.array([p]+[(1-p)/3]*3)
    v=VALUES if name!='alike' else VALUES[[0,0]]
    return rate,v

def observations(name):
    """Incremental sufficient statistics for paid trial histories."""
    rate,v=population(name)
    # In the fork, a day can have the first job live, later jobs only,
    # or no work. Pair the success noise and first application exactly.
    fork=name in ('shock','four','alike')
    s=CONDITIONS.index('four' if fork else name)
    rng=np.random.default_rng([137101,s])
    w=np.zeros((N,2,4))
    amount=np.zeros_like(w)
    for i,n in enumerate(AGES):
        extra=n-(AGES[i-1] if i else 0)
        if fork:
            mix=[1/16]+[1/6]*3+[7/48]*3
            ix=[0,1,2,3]+([0]*3 if name=='shock' else [1,2,3])
        else:
            mix=rate
            ix=range(4)
        counts=rng.multinomial(extra,mix,size=(N,2))
        shocks=rng.normal(size=counts.shape)*np.sqrt(counts)*.12
        for j,a in enumerate(ix):
            w[:,:,a]+=counts[:,:,j]
            amount[:,:,a]+=counts[:,:,j]*v[None,:,a]+shocks[:,:,j]
        assert np.all(w.sum(-1)==n)
        stats=np.divide(amount,w,out=np.zeros_like(w),where=w>0)
        yield n,w/n,stats

def grade(rate,v):
    # Empirical mean for the given buyer's grade. For a grade never
    # encountered, fall back to the unconditional personal estimate.
    den=np.einsum('cst,nrt->ncrs',SHARE,rate)
    num=np.einsum('cst,nrt->ncrs',SHARE,rate*v)
    prior=(rate*v).sum(2)[:,None,:,None]
    return np.clip(np.where(den>0,num/np.where(den>0,den,1.),prior),0,F)

def profit(bid,rate,v):
    # Integral from 0 up to threshold, divided by full price range.
    return (rate[:,None]*(bid*(v[:,None]-bid/2))).sum(-1)/F

def select(a,ix):return a[np.arange(len(a)),ix]

def lottery(gain):
    # For each pair of rules the smaller surplus is the minimum of
    # two lines. Test both endpoints and the crossing, if interior.
    pure=gain.min(-1)
    arg=pure.argmax(1)
    best=select(pure,arg)
    gap=gain[:,:,0]-gain[:,:,1]
    i,j=np.triu_indices(gain.shape[1],1)
    den=gap[:,i]-gap[:,j]
    mix=-gap[:,j]/np.where(den==0,1.,den)
    first=mix*gain[:,i,0]+(1-mix)*gain[:,j,0]
    a=np.where((mix>0)&(mix<1)&(den!=0),first,-np.inf)
    ix=a.argmax(1)
    use=select(a,ix)>best+1.e-12
    left=np.where(use,i[ix],arg)
    right=np.where(use,j[ix],arg)
    prob=np.where(use,select(mix,ix),1.)
    return left,right,prob,best

def reform(bid,learned,actual,rate,v,truth,cash):
    # At each threshold compare all assessment pairs by separating the two
    # price intervals. The workers observe the cut along with the final grade.
    n=len(rate)
    winner=np.full(n,-np.inf)
    choice=np.zeros(n)
    earnings=np.zeros((n,2))
    tested=np.zeros_like(earnings)
    post=np.zeros((n,2,4))
    left=np.zeros(n,int)
    right=left.copy()
    for edge in LEVEL:
        capped=np.minimum(edge,bid)
        low=profit(capped,rate,v)
        high=learned-low
        real=profit(capped,truth,cash)
        first=low.sum(2).argmax(1)
        last=high.sum(2).argmax(1)
        e=select(low,first)+select(high,last)
        a=select(real,first)+select(actual-real,last)
        take=e.sum(1)>winner+1.e-12
        winner[take]=e.sum(1)[take]
        choice[take]=edge
        left[take]=first[take]
        right[take]=last[take]
        earnings[take]=e[take]
        tested[take]=a[take]
        post[take]=select(bid,first if edge>.20 else last)[take]
    return choice,earnings,tested,post,left,right

def meeting(name,rate,v,unit=COST,extra=EXTRA):
    dist,price=population(name)
    truth=np.broadcast_to(dist,rate.shape)
    cash=np.broadcast_to(price,rate.shape)
    n=len(rate)
    offers=grade(rate,v)
    est,real=[profit(offers,p,r) for p,r in [(rate,v),(truth,cash)]]
    bid=offers[:,:-1]
    total=est[:,:-1]
    paid=real[:,:-1]
    # Each partner has its own outside option and may decline.
    fee=unit*(MAPS.max(1)>0)[None,:,None]
    outside=(total-fee).argmax(1)
    own=lambda a:np.take_along_axis(a,outside[:,None,:],axis=1)[:,0]
    private=own(total-fee)
    income=own(paid-fee)
    base=np.take_along_axis(bid,outside[:,None,:,None],axis=1)[:,0]
    surplus=total-unit/2-private[:,None,:]
    first,last,t,det=lottery(surplus)
    def both(a):return t[:,None]*select(a,first)+(1-t[:,None])*select(a,last)
    g=both(surplus)
    yes=g.min(1)>1.e-12
    hired=np.where(yes[:,None],both(total)-unit/2,private)
    net=np.where(yes[:,None],both(paid)-unit/2,income)
    margin=net-income
    decline=(surplus[:,SEPARATE].min(-1).max(1)<=0)
    consent=((total[:,SEPARATE]-unit/2-hired[:,None,:]).min(-1).max(1)<=0)
    left=np.where(yes[:,None,None],select(bid,first),base)
    right=np.where(yes[:,None,None],select(bid,last),base)
    empty=np.minimum(left[:,:,0],right[:,:,0]).min(1)>.25
    neither=np.maximum(left[:,:,0],right[:,:,0]).max(1)<=.20
    solo=base[:,:,0].max(1)<=.15
    e,report,informed,post,m1,m2=reform(bid,total,paid,rate,v,truth,cash)
    ready=report-unit/2-hired
    switch=(ready>extra).all(1)
    net_gain=informed-unit/2-net-extra
    threshold=((post[:,:,0]<=.20)&(post[:,:,1]>.20)).all(1)
    fourth=(est[:,-1]-unit/2-hired>extra).all(1)
    dummy=select(total,total.sum(2).argmax(1))
    placebo=(dummy-unit/2-hired>extra).all(1)
    actual=both(paid)-unit/2-income
    refuse= (select(surplus,first).min(1)<0)*t+(1-t)*(select(surplus,last).min(1)<0)
    # Errors on separate and empty states at .20 for purchase hypotheses.
    def confusion(z):
        return np.mean((z>.2)!=(price[None]>.2),axis=(1,2))
    benefit=margin.mean(1)
    cost=net_gain.mean(1)
    size_gain=(ready.mean(1))
    return dict(join=yes,deterministic=det>1.e-12,draw=(t<1)&yes,
                withdraw_after_draw=refuse*yes,gain=benefit,loser=(margin.min(1)<-1.e-12),
                worst=margin.min(1),outside_private=(outside>0).all(1),
                all_buy=empty,nobody=neither,solo=solo,
                pivotal=empty&solo&yes,good=empty&solo&yes&(margin.min(1)>1.e-12),
                no_change=yes&empty&consent,no_separate=decline,
                bid=((1-t)*right[:,:,0].mean(1)+t*left[:,:,0].mean(1)),
                loss_share=actual.mean(1),proposed=g.min(1),
                edge=e,notice=switch,price_early=size_gain,
                accurate_edge=switch&(abs(e-.48)<.04000001),
                vote_both=switch&threshold,
                early_net=switch*cost,early_bad=switch&(net_gain.min(1)<-1.e-12),
                fourth=fourth,dummy=placebo,more=fourth&~placebo,
                first=first,last=last,share=t,map_low=m1,map_high=m2,
                before_error=confusion(left)*t+confusion(right)*(1-t),
                after_error=confusion(post))

if __name__=='__main__':
    for name in CONDITIONS:
        a,b=population(name)
        stats=meeting(name,np.broadcast_to(a,(1,2,4)),b[None])
        print(name, {k:round(float(x[0]),6) for k,x in stats.items() if k in
            ('join','deterministic','gain','bid','edge','notice','price_early','share','map_low','map_high')})
