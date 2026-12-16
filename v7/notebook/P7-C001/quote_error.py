"""Stress exact bisection with reporting errors, distinct from changes to the decision itself."""
from pathlib import Path
import sys
import numpy as np
from quote7 import CHARGE,BOUND,STEPS,bounds
from office7 import panel,fixed,steady,gross,M,save,se
from probes7 import FIRST,N


def stress(x,eps,scheme,teacher,reps=128):
    _,l,h,_,v,*_=fixed(x)
    low,high,w,p,s=[y[:,:,None] for y in steady(l,h)]
    v=v[:,:,None]
    old=gross(M*p,v)-s
    cutoff=np.stack([l,h])[:,:,:,None]
    rng=np.random.default_rng([9917,int(eps*1000)])
    dims=cutoff.shape[:-1]+(reps,)
    below=np.zeros(dims)
    above=np.ones(dims)
    state=np.zeros(dims[1:],dtype=int)
    cost=np.zeros_like(state)
    chosen=np.zeros_like(state,dtype=bool)
    paid=np.zeros(state.shape)
    invalid=np.zeros_like(chosen)
    for k in range(1,STEPS+1):
        mid=(below+above)/2
        honest=M*mid<cutoff
        one,two,three=[rng.random(dims)<eps for _ in range(3)]
        live=state==0
        if scheme=="single":
            error=one
            cost+=2*live
        else:
            if scheme=="persistent":
                two=three=one
            error=(one&two)|(one&three)|(two&three)
            cost+=live*(4+(one!=two).sum(0))
        answer=honest^error
        below=np.where(answer,mid,below)
        above=np.where(answer,above,mid)
        lo,hi=below
        a,b=above
        clash=lo>b
        r,q=bounds(lo,hi),bounds(a,b)
        nu=np.minimum(r*(1-r),q*(1-q))
        floor=M*nu*np.maximum(0,hi-a)**2/2-.5*(BOUND+M)*(q-r)
        up=np.clip(.5,r,q)
        ceiling=M*up*(1-up)*(b-lo)**2/2
        done=live&(clash|(floor>CHARGE)|(ceiling<=CHARGE))
        approve=done&~clash&(floor>CHARGE)
        state[done]=k
        invalid|=clash&done
        chosen|=approve
        actual=gross(M*(r+q)/2,v)-old-CHARGE
        paid[approve]=actual[approve]
    # Cycles with an unresolved decision at 22 stop without a purchase.
    for fee in (0,.00001,.0001):
        got=paid-cost*fee
        yield dict(teacher=teacher,error=eps,procedure=scheme,fee=fee,reps=reps,
            queries=cost.mean(),conflict=invalid.mean(),approved=chosen.mean(),
            mistaken=(chosen&(s<=CHARGE)).mean(),missed=(~chosen&(s>CHARGE)).mean(),
            bad=(paid< -1.e-10).mean(),harm=np.maximum(-paid,0).mean(),
            net=got.mean(),se=se(got.mean((1,2))),total_loss=(got< -1.e-10).mean())


def report(work,out):
    x=panel(work,32,N,FIRST)
    table=[]
    for i,a in enumerate(("A","B")):
        for e in (0.,.02,.10):
            for rule in ("single","vote","persistent"):
                table.extend(stress(x[:,:,i],e,rule,a))
        # Same error in repeated identical questions should give the same decision as a single report.
        for j in range(0,27,9):
            for k in ("conflict","approved","mistaken","missed","bad","net"):
                assert table[27*i+j][k]==table[27*i+j+6][k]
    save(out/"quote_errors.csv",table)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
