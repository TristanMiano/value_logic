"""Recover both responses at a single price. Simulate linked and unlinked price tapes."""
from pathlib import Path
import sys
import numpy as np
from office7 import (M,COST,A,B,OPTION,INITIAL,SIZE,FIRST,WIDTH,save,se,
                     fixed,rollout,panel,steady,gross)


def review(p,x,start):
    # Optimize the plan specific to the incumbent. Vote separately on deletion now.
    y=x[0].round(11).argmax(-1)
    j=np.arange(len(start))
    yy=y[start]
    scores=x[0,:,yy].copy()
    scores[:,1]-=p
    state=(scores[:,1]>scores[:,0]+1.e-10).astype(int)
    same=np.abs(scores[:,1]-scores[:,0])<1.e-10
    state[same]=start[same]
    return state,y[state],x[1,state,y[state]]-p*state


def pulse(x,low,high,c):
    # Observe both routes, small and large price pulses, then repeated review.
    price=np.array([-3,3, c,c, c-.005,c+.005,c-.03,c+.03,-3,3])
    initial=np.arange(len(price))%2
    chosen,_,_=review(price,x,initial)
    assert chosen[0]==1 and chosen[1]==0
    after,y,v=review(np.full(len(chosen),c),x,chosen)
    again,yy,vv=review(np.full(len(chosen),c),x,after)
    assert np.array_equal(after,again) and np.array_equal(y,yy)
    active=(low<c-1.e-10) and high>c+1.e-10
    if active:assert after[0]!=after[1]
    assert np.allclose(v,vv)
    return (int(after[0]!=after[1]),float(v[0]-v[1]))


def examine(x,l,h,c=.04):
    # Give a temporary subsidy or additional charge to break a tie in practice.
    kick=np.array([0,.002,.005,.01,.02,.04,.08,.16,.32,3])
    start=np.zeros(len(kick)*2,dtype=int)
    initial=np.concatenate([start[:len(kick)],1-start[len(kick):]])
    state,y,v=review(c,x,initial)
    next_state,_,_=review(c+np.r_[-kick,kick],x,state)
    final,yy,vv=review(c,x,next_state)
    again,_,_=review(c,x,final)
    assert np.array_equal(again,final)
    if l<c<h:assert final[len(kick)-1]==1 and final[-1]==0
    n=len(kick)
    return kick,(state!=final).reshape(2,n), (vv-v).reshape(2,n)


def stress(x,l,h):
    # Two starting states per person. Test the consequences of a temporary shock.
    px=[(i,j) for i in range(len(l)) for j in range(2)]
    exact=np.array([pulse(x[i,j],l[i,j],h[i,j],COST) for i,j in px])
    details=[examine(x[i,j],l[i,j],h[i,j]) for i,j in px]
    hs=details[0][0]
    flip,delta=[np.stack([r[k] for r in details]) for k in (1,2)]
    np.testing.assert_array_equal(flip[:,:,-1],np.repeat(exact[:,:1],2,axis=1))
    for start in (0,1):
        for i,amount in enumerate(hs):
            yield dict(initial=start,shock=amount,changed=flip[:,start,i].mean(),
                       gain=delta[:,start,i].mean(),adverse=(delta[:,start,i]<-1.e-10).mean())


def trace(x,l,h,w):
    # Same tape and independent prices at each step, two opposing sign goals.
    # Initial states zero and one. Compare same buyer across starts and across copies.
    rng=np.random.default_rng([13119,72119])
    y=x[:,:,0].round(11).argmax(-1)
    width=128
    n=len(x)
    state=np.broadcast_to(np.arange(2),(n,2,width,2,2)).copy()
    i,j=[a[:,:,None,None,None] for a in np.indices((n,2))]
    for k in range(1,129):
        # Tape zero common across both opponents, tape one independent.
        c=rng.uniform(0,M,(n,2,width,2,1))
        c[:,1,:,0]=c[:,0,:,0]
        plan=y[i,j,state]
        delta=x[i,j,0,1,plan]-x[i,j,0,0,plan]
        state=(delta>c).astype(int)
        if k in (1,2,4,8,16,32,64,128):
            p0=state[:,:,:,0,:]
            together=p0[:,0]!=p0[:,1]
            a=(p0[:,:,:,0]!=p0[:,:,:,1]).mean((1,2))
            px=(state[:,:,:,0,0]!=state[:,:,:,1,1]).mean()
            expected=w**k
            assert abs(a.mean()-expected.mean())<.020
            yield dict(t=k,still=a.mean(),expected=expected.mean(),independent=px,
                unlike_same=together.mean(),unlike_private=(state[:,0,:,1,:]!=state[:,1,:,1,:]).mean(),
                unlike_start=(state[:,0,:,0,0]!=state[:,1,:,0,1]).mean())


def logs(low,high,q,true,gain):
    # Stationary binary records for the same person, independently repeated.
    # No price, utility or counterfactual records used in the estimators.
    rng=np.random.default_rng([81125,672])
    n=len(q)
    low,high,q,true,gain=[v[...,None] for v in (low,high,q,true,gain)]
    shape=(n,2,48)
    state=rng.random(shape)<q
    amount=np.zeros(shape)
    stay=np.zeros(shape)
    old=gross(low,true)*(1-q)+gross(high,true)*q
    fee=.001
    for t in range(1,1025):
        new=rng.uniform(0,M,shape)<np.where(state,high,low)
        amount+=new
        stay+=(new&state)
        state=new
        if t in (16,32,128,512,1024):
            est=amount/t
            variance=est*(1-est)
            cov=stay/t-est**2
            rho=np.clip(np.divide(cov,variance,out=np.zeros_like(est),where=variance>0),0,1)
            pred=M*variance*rho**2/2
            buy=pred>fee
            got=gross(M*est,true)-old
            actual=(got-fee)*buy
            yield dict(t=t,buy=buy.mean(),joint=buy.all(1).mean(),mae=np.abs(gain-pred).mean(),
                loss=(actual< -1.e-10).mean(),correct=(buy==(gain>fee)).mean(),
                mean=actual.mean(),se=se(actual.mean((1,2))),always=got.mean()-fee,
                full=np.maximum(0,gain-fee).mean(),frequency=np.abs(est-q).mean())


def report(work,out):
    waves,steps,tapes=[],[],[]
    for w in WIDTH:
        value=panel(work,w)
        for a in (A,B):
            meta=dict(width=w,teacher=OPTION[a])
            x=value[:,:,INITIAL.index(a)]
            _,l,h,t,true,*_=fixed(x)
            low,high,z,q,gain=steady(l,h)
            for rows,trial in [(waves,stress(x,l,h)),(steps,trace(x,l,h,z)),
                               (tapes,logs(low,high,q,true,gain))]:
                rows.extend(dict(**meta,**s) for s in trial)
    save(out/"office_shocks.csv",waves)
    save(out/"office_routes.csv",steps)
    save(out/"office_logs.csv",tapes)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
