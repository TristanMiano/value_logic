"""One recurrent trading rule. The same good and a claim to its proceeds."""
from pathlib import Path
import argparse
import time
import numpy as np
from numba import njit,prange,set_num_threads

from support import stamp,child
from island import basis,sphere,issue,react,spawn

# Redraw, visibility, thin-market frequency, physical trade availability,
# additional external return per physical good, coordinate change, reverse roles.
CASES = {
    'closed': (.15,.70,.3,0.,0.,0,0),
    'quarter':(.15,.70,.3,.25,0.,0,0),
    'complete':(.15,.70,.3,1.,0.,0,0),
    'premium':(.15,.70,.3,1.,.75,0,0),
    'absent':(.15,.70,0.,0.,0.,0,0),
    'slow':(.04,.70,.3,0.,0.,0,0),
    'fast':(.8,.70,.3,0.,0.,0,0),
    'told':(.15,1.,.3,0.,0.,0,0),
    'mix':(.15,.70,.3,0.,0.,1,0),
    'mixAll':(.15,.70,.3,1.,0.,1,0),
    'flip':(.15,.70,.3,0.,0.,0,1),
    'scarce':(.15,.70,.3,.02,0.,0,0),
    'posted':(.15,1.,.3,1.,0.,0,0),
    'paper':(.15,1.,.3,0.,0.,0,1),
    'equal':(.80,1.,.55,1.,0.,0,0),
    'reverse':(.80,1.,.55,0.,0.,0,1),
    'rareReview':(.80,1.,.55,.02,0.,0,0),
    'allReview':(.80,1.,.55,.25,0.,0,0),
    'credits':(.8,1.,.55,1.,.75,0,0),
    'tax':(.8,1.,.55,1.,-.75,0,0),
    'uniform':(.80,1.,.55,0.,0.,0,0),
    'renewed':(.8,.7,.55,0.,0.,0,0),
    'trial':(.8,1.,.55,0.,0.,1,0),
}


@njit(cache=True)
def market(pop,turn,vis,low,rate,extra,mix,reverse,days,trades):
    n=len(pop)
    w=np.tanh(pop[:,:,0])
    new=np.empty_like(w)
    pay=np.zeros(n)
    flow=0.
    r=base=0.
    for t in range(days):
        # Same number of draws under every condition.
        redraw,rich,special,posted,dock,side=np.random.random(6)
        if t==0 or redraw<turn:
            r=1. if rich<.5 else -1.
            if special<low:
                r*=0. if special<low*.5 else .25
        if t==0 or dock<.25:
            base=1. if side<.5 else -1.
        h=.75*base-1.5*flow
        # Food, exchange rate, unused input, harbor. No separate quote.
        obs=issue(mix,1. if posted<vis else 0.,r,0.,h)
        for j in range(n):
            react(pop[j],w[j],obs,new[j])
        w,new=new,w
        flow=0.
        for _ in range(trades):
            x=sphere()
            authorized=np.random.rand()<rate
            if abs(r)<.5 and not authorized:
                if reverse:
                    x[2]=0.
                else:
                    x[1]=0.
            # Offer x is not rescaled after withdrawal.
            shown=mix@x
            worth=x[0]+r*(x[1]+x[2])+extra*x[1]+h*x[3]
            net=0.
            for j in range(n):
                c=0.
                for col in range(4):
                    c+=w[j,col]*shown[col]
                action=1. if c>=0. else -1.
                pay[j]+=action*worth
                net+=action
            flow+=net*x[3]/(n*trades)
    return pay/(days*trades)


@njit(cache=True,parallel=True)
def evolve(seeds,turn,vis,low,rate,extra,mix,reverse,stops,n,days,trades):
    keep=np.empty((len(seeds),len(stops),4,10))
    result=np.empty((len(seeds),len(stops)))
    for i in prange(len(seeds)):
        np.random.seed(seeds[i])
        pop=np.random.randn(n,4,10)*.4
        index=0
        for g in range(stops[-1]+1):
            pay=market(pop,turn,vis,low,rate,extra,mix,reverse,days,trades)
            if g==stops[index]:
                keep[i,index]=pop[np.argmax(pay)]
                result[i,index]=pay.mean()
                index+=1
            if g<stops[-1]:
                pop=spawn(pop,pay,1)
    return keep,result


def run(out,key,count,cases,stops,jobs):
    seeds=np.array([child(key,i) for i in range(count)],np.int64)
    assert len(set(seeds))==count
    set_num_threads(jobs)
    starts=time.perf_counter()
    for name in cases:
        turn,vis,low,rate,extra,mix,reverse=CASES[name]
        pop,score=evolve(seeds,turn,vis,low,rate,extra,basis(mix),reverse,
                         np.asarray(stops),56,40,8)
        stamp(out,'claims_'+name,pop=pop,score=score,stops=stops,seeds=seeds,
              key=key,type=name,params=CASES[name])
        print(name,round(time.perf_counter()-starts,2),score.mean(0).round(3),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--count',type=int,default=24)
    p.add_argument('--jobs',type=int,default=8)
    p.add_argument('--cases',nargs='+',default=list(CASES))
    p.add_argument('--stops',nargs='+',type=int,default=[0,100,400,1200])
    a=p.parse_args()
    run(a.out,a.key,a.count,a.cases,a.stops,a.jobs)
