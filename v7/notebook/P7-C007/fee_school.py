"""Select on appointing a delegate, expose no absolute shell proceeds on those choices."""
from pathlib import Path
import argparse
import time
import numpy as np
from numba import njit,prange,set_num_threads
from support import child,stamp
from island import basis,sphere,issue,react,spawn


# Appointment condition, frequency, eligibility (0 low, 1 quarter, 2 zero, 3 active),
# external premium and ordinary trade availability on thin days (0 certificate,
# 1 shell, 2 both, 3 neither).
PANEL={
    'none': ('paired',0.,0,0.,0),
    'taught':('paired',.25,0,0.,0),
    'rare':('paired',.025,0,0.,0),
    'trial':('paired',.10,0,0.,0),
    'flood':('paired',1.,0,0.,0),
    'receipt':('receipt',.25,0,0.,0),
    'fixed':('fixed',.25,0,0.,0),
    'free':('free',.25,0,0.,0),
    'quarter':('paired',.50,1,0.,0),
    'zero':('paired',.50,2,0.,0),
    'deep':('paired',.25,3,0.,0),
    'whole':('paired',0.,0,0.,2),
    'bonus':('paired',.25,0,.75,0),
    'paid':('paired',0.,0,.75,0),
    'award':('receipt',.25,0,.75,0),
    'cost':('paired',.25,0,-.75,0),
    'debit':('paired',0.,0,-.75,0),
    'only':('paired',.25,0,0.,3),
    'dual':('paired',.25,0,0.,1),
    'instead':('paired',0.,0,0.,1),
}


@njit(cache=True)
def play(pop,mode,rate,site,g,access,days,trades):
    n=len(pop)
    w=np.tanh(pop[:,:,0])
    new=np.empty_like(w)
    pay=np.zeros(n)
    flow=0.
    r=base=0.
    m=np.eye(4)
    for t in range(days):
        redraw,rich,special,posted,dock,side=np.random.random(6)
        if t==0 or redraw<.8:
            r=1. if rich<.5 else -1.
            if special<.55:
                r*=0. if special<.275 else .25
        if t==0 or dock<.25:
            base=1. if side<.5 else -1.
        h=.75*base-1.5*flow
        obs=issue(m,1.,r,0.,h)
        for j in range(n):
            react(pop[j],w[j],obs,new[j])
        w,new=new,w
        flow=0.
        # The same hidden lottery of dates and menus in every treatment.
        eligible=(abs(r)<.5 if site==0 else (abs(r)==.25 if site==1
                   else (r==0. if site==2 else abs(r)==1.)))
        for _ in range(trades):
            x=sphere()
            offer=np.random.rand()
            p=2*np.random.rand()-1.
            if eligible and offer<rate:
                if mode==1:
                    p=0.
                if mode==2:
                    p=1. if p>0 else -1.
                x[3]=0.
                if mode==3:
                    x[0]=g-p
                    x[1]=x[2]=0.
                else:
                    x[0]=-p
                    x[1]=1.
                    x[2]=-1.
                worth=g-p
            else:
                if access==4:  # Extension for study 25, shell absent even at high prices.
                    x[1]=0.
                elif abs(r)<.5:
                    if access==0 or access==3:
                        x[1]=0.
                    if access==1 or access==3:
                        x[2]=0.
                worth=x[0]+r*(x[1]+x[2])+g*x[1]+h*x[3]
            net=0.
            for j in range(n):
                answer=0.
                for k in range(4):
                    answer+=w[j,k]*x[k]
                a=1. if answer>=0 else -1.
                pay[j]+=a*worth
                net+=a
            flow+=net*x[3]/(n*trades)
    return pay/(days*trades)


@njit(cache=True,parallel=True)
def evolve(seeds,mode,rate,site,g,access,steps):
    ids=np.empty((len(seeds),len(steps),4,10))
    quality=np.empty((len(seeds),len(steps)))
    for i in prange(len(seeds)):
        np.random.seed(seeds[i])
        pop=np.random.randn(56,4,10)*.4
        j=0
        for epoch in range(steps[-1]+1):
            v=play(pop,mode,rate,site,g,access,40,8)
            if epoch==steps[j]:
                ids[i,j]=pop[np.argmax(v)]
                quality[i,j]=np.mean(v)
                j+=1
            if epoch<steps[-1]:
                pop=spawn(pop,v,1)
    return ids,quality


def cycle(out,key,n,names,jobs):
    steps=np.asarray([0,60,240,600,1200])
    seeds=np.asarray([child(key,i) for i in range(n)],np.int64)
    set_num_threads(jobs)
    start=time.perf_counter()
    for label in names:
        mode,rate,site,g,access=PANEL[label]
        code=['paired','free','fixed','receipt'].index(mode)
        genes,score=evolve(seeds,code,rate,site,g,access,steps)
        stamp(out,'office_'+label,pop=genes,quality=score,stops=steps,seeds=seeds,key=key)
        print(label,round(time.perf_counter()-start,2),score.mean(0).round(3),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--count',type=int,default=24)
    p.add_argument('--jobs',type=int,default=10)
    p.add_argument('--cases',nargs='+',default=list(PANEL))
    a=p.parse_args()
    cycle(a.out,a.key,a.count,a.cases,a.jobs)
