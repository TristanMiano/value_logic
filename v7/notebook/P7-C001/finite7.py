"""Simultaneously valid limits for the price of procedural change from finite judgment files."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import betaln,xlogy
from office7 import M,A,B,INITIAL,panel,fixed,steady,gross,save,se

DELTA=.05
FEE=.001
DATES=(512,4096,32768,131072)
REPS=8


def intervals(k,n,delta=DELTA/8):
    # Invert Jeffreys beta-mixture likelihood-ratio test, including endpoints.
    assert ((k>=0)&(n>=k)).all()
    bound=betaln(k+.5,n-k+.5)-betaln(.5,.5)+np.log(delta)
    def admissible(p):
        return xlogy(k,p)+xlogy(n-k,1-p)>=bound
    mode=np.divide(k,n,out=np.full_like(k,.5,dtype=float),where=n>0)
    assert admissible(mode).all()
    edges=[]
    for x in (0.,1.):
        outside=np.full_like(mode,x)
        inside=mode.copy()
        for _ in range(44):
            mid=.5*(outside+inside)
            ok=admissible(mid)
            outside=np.where(ok,outside,mid)
            inside=np.where(ok,mid,inside)
        edges.append(outside)
    return np.stack(edges)


def limits(entries,exits,zeros,ones):
    a,b=intervals(entries,zeros),intervals(exits,ones)
    pmin=a[0]/(a[0]+b[1])
    pmax=a[1]/(a[1]+b[0])
    nu=np.minimum(pmin*(1-pmin),pmax*(1-pmax))
    return a[0]+b[0],a[1]+b[1],nu,pmin,pmax


def cap(lo,hi,nu):
    # The smallest possible gain is zero if no other respondent supplies information.
    width=np.maximum(0,1-np.divide(hi,lo,out=np.ones_like(hi),where=lo>0))
    return M*nu*width**2/2


def purchase(work,w,base,n):
    mat=panel(work,w,n,base)
    data=[]
    for j in range(2):
        _,l,h,_,true,*_=fixed(mat[:,:,j])
        low,high,k,p,gain=steady(l,h)
        data.append(np.stack([low/M,high/M,p,gain,true],-1))
    return np.concatenate(data,axis=1).transpose(2,0,1)[:,:,:,None]


def trial(work,w,base,n,z):
    low,high,p,s,v=purchase(work,w,base,n)
    old=gross(M*p,v)-s
    shape=(n,4,REPS)
    common=(n,1,REPS)
    # Independent random dates per start/tape. Common percentile across all four customers.
    rng=np.random.default_rng([97521,base,int(z*1000)])
    initial=np.zeros(shape,dtype=bool)
    def update(state):
        return rng.random(common)<np.where(state,high,low)
    for _ in range(512):
        initial=update(initial)
    # An always-frozen practice starts at zero. The conditional baseline stays there.
    old=np.where((low<=0)&(high>=1),0,old)
    s=np.where((low<=0)&(high>=1),0,s)
    state=initial
    # Process geometric runs in one operation. Start the record after a settled choice.
    visits=np.zeros(shape,dtype=np.int64)
    enter=visits.copy()
    leave=visits.copy()
    at=np.zeros(common,dtype=np.int64)
    fresh=rng.geometric(z,common)
    for end in DATES:
        while np.any(fresh<=end):
            active=fresh<=end
            visits+=state*np.where(active,fresh-at,0)
            new=np.where(active,update(state),state)
            enter+=(~state)&new
            leave+=state&(~new)
            at=np.where(active,fresh,at)
            fresh+=active*rng.geometric(z,common)
            state=new
        visits+=state*(end-at)
        at[:]=end
        assert (enter-leave==state.astype(int)-initial).all()
        phat=(visits+enter-leave)/end
        # Counts include only indicator observations and the initial practice.
        lo,hi,nu,_,_=limits(enter,leave,end-visits,visits)
        both=visits*(end-visits)>0
        sm=np.divide(enter,end-visits,out=np.zeros(shape),where=both)
        sm+=np.divide(leave,visits,out=np.zeros(shape),where=both)
        nu0=phat*(1-phat)
        comp=s[:,2:]
        due=comp>FEE
        use=gross(M*phat[:,2:],v[:,2:])-old[:,2:]-FEE
        for name,subset in (("pair",slice(2,None)),("panel",slice(None))):
            con=cap(lo[:,subset].max(1,keepdims=True),hi[:,2:],nu[:,2:])
            plug=cap(sm[:,subset].max(1,keepdims=True),sm[:,2:],nu0[:,2:])
            for tag,g in (("lower",con),("plugin",plug)):
                take=g>FEE
                net=use*take
                missed=(~take)&due
                yield dict(width=w,base=base,starts=n,z=z,t=end,group=name,estimate=tag,
                      actual=due.sum(),share=take.mean(),claimed=take.sum()/REPS,
                      erroneous=(take&~due).sum()/REPS,missed=missed.sum()/REPS,
                      wrong_bound=(g>comp+1.e-9).any(1).mean(),
                      net=net.mean(),se=se(net.mean((1,2))),
                      loss=(net< -1.e-10).mean(),best=np.maximum(0,comp-FEE).mean())


def report(work,out):
    rows=[]
    for w in (8,32,96):
        rows.extend(trial(work,w,7101,96,.10))
    save(out/"finite_bounds.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
