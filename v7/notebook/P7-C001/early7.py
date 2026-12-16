"""Sensitivity of paid paths, including assignment followed by equal access."""
from pathlib import Path
import sys
import numpy as np
from course_choice import (WORLDS,ALL,COUNT,FEE,SWAP,RATE,eval_policy,results,pick0,
                           save,se,TASKS,CHANNELS)
from course_test import data,CASES


def resources(g,r,t):
    for cost,sw,cap in [(RATE,.002,c) for c in (.012,.015,.017,.020,.030)]+[
           (COUNT*FEE,0,.03),(COUNT*0.,0,.03)]:
        a,h,f=eval_policy(r,t,cost=cost,limit=cap)
        best=eval_policy(t,t,cost=cost,limit=cap)[1]
        one=eval_policy(t,t,"one",cost=cost,limit=cap)[1]
        z=ALL[a]
        p=z>=3
        for k,ix in CASES.items():
            def mean(v):return v[:,ix].mean()
            extra=(best-one)[:,ix].mean(1)
            yield dict(game=g,goals=k,fee=cost[3,-1],change=sw,limit=cap,
                paid=mean(p.any(2)),start=mean(p[:,:,0]),finish=mean(p[:,:,2]),
                exit=mean(p[:,:,0]&~p[:,:,2]),switch=mean(SWAP[a].any(2)),
                blend=mean((z==7).any(2)),score=mean(h),final=mean(f),
                freedom=extra.mean(),se=se(extra))


def assigned(g,r,t):
    cost=COUNT*.005
    cost[:,0]=0
    # Compare exactly the same second- and third-round prices regardless of assignment.
    r=r.copy()
    r[:,0]=0
    def forced(k,ban):
        use=((ALL[:,1:]==k)|((k<5)&(ALL[:,1:]==7))).any(1) if k>=3 else np.zeros(len(ALL),bool)
        mask=(ALL[:,0]==k)&(cost.sum(1)<=.010000001)&~(use&ban)
        value=r.sum(1).transpose(0,2,1)-cost.sum(1)
        a=pick0(value,mask)
        scores=results(t,a,cost)[0]
        return (a,results(r,a,cost)[0].sum(2),scores[:,:,1:].sum(2),scores[:,:,0])
    base,u,v,_=forced(0,False)
    for k in (3,4,5,6):
        a,m,y,f=forced(k,False)
        a2,_,w,_=forced(k,True)
        offer=np.where(m>u+1.e-10,a,base)
        def return_to(ids):
            z=ALL[ids][:,:,1:]
            return ((z==k)|((k<5)&(z==7))).any(2)
        ix=slice(2) if k<5 else slice(2,4)
        def mean(x):return x[:,ix].mean()
        yield dict(game=g,axis=TASKS[int(k>=5)],sponsor=CHANNELS[k],first=mean(f),
            renew=mean(return_to(a)),reset=mean(return_to(base)),option=mean(return_to(offer)),
            repeat_solo=mean((ALL[a][:,:,1:]==k).any(-1)),
            repeat_solo_reset=mean((ALL[base][:,:,1:]==k).any(-1)),
            erase=mean(m<=u+1.e-10),damage=mean(v-y),access=mean(y-w),
            restore=mean(np.where(m>u+1.e-10,0,v-y)))


def report(work,out):
    arms,grants=[],[]
    for g in WORLDS:
        _,obs,test=data(work,g)
        arms.extend(resources(g,obs["market"],test))
        grants.extend(assigned(g,obs["market"],test))
    save(out/"course_budgets.csv",arms)
    save(out/"course_grants.csv",grants)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
