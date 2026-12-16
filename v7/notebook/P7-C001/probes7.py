"""Retain four answers per date. Intervene on incumbents and audit both responses."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import beta,t
from finite7 import intervals,limits,cap,purchase,DELTA,FEE,REPS
from office7 import M,gross,save,se

DATES=(512,4096,32768,131072)
FIRST=7601
N=64


def div(a,b):
    return np.divide(a,b,out=np.full_like(a,.5,dtype=float),where=b>0)


def exact(k,n):
    # Simultaneous within this procedure across two roles, two parameters, four looks.
    a=DELTA/16
    lo=np.where(k>0,beta.ppf(a/2,np.maximum(k,1),n-k+1),0.)
    hi=np.where(n>k,beta.ppf(1-a/2,k+1,np.maximum(n-k,1)),1.)
    return lo,hi


def counter(replies,total,ci):
    yes,no=replies
    lo,_=ci(total-yes-no,total)
    lower,upper=ci(yes,yes+no)
    minimum=np.minimum(lower*(1-lower),upper*(1-upper))
    return M*minimum*lo**2/2,div(yes,yes+no)


def generate(work):
    low,high,p,s,v=purchase(work,32,FIRST,N)
    old=gross(M*p,v)-s
    shape=(N,4,REPS)
    common=(N,1,REPS)
    rng=np.random.default_rng([97521,FIRST,100])
    state=np.zeros(shape,dtype=bool)
    for _ in range(512):
        state=rng.random(common)<np.where(state,high,low)
    twin=~state
    counts=np.zeros((11,)+shape,dtype=np.int64)
    visits,enter,leave,starts,extra0,extra1,hits0,hits1,yes,no,on=counts
    at=np.zeros(common,dtype=np.int64)
    fresh=rng.geometric(.1,common)
    b=np.s_[:,2:,:]
    # For always-frozen practices start retained. No information about p in that file.
    frozen=(low<=0)&(high>=1)
    old=np.where(frozen,0,old)
    s=np.where(frozen,0,s)
    # Additional fresh service uses an independent sequence of quotes with the same common law.
    independent=np.zeros_like(counts[:2])
    q=np.random.default_rng([3417,FIRST])
    previous=0
    for end in DATES:
        while np.any(fresh<=end):
            tick=fresh<=end
            visits+=state*np.where(tick,fresh-at,0)
            draw=rng.random(common)
            response0=draw<low
            response1=draw<high
            yes+=tick&response0
            no+=tick&~response1
            starts+=tick
            on+=tick&state
            new=np.where(tick,np.where(state,response1,response0),state)
            enter+=(~state)&new
            leave+=state&(~new)
            # Retain at most one reply at a given price for any one initial state.
            each0=tick&~(twin&state)
            each1=tick&(twin|state)
            extra0+=each0
            extra1+=each1
            hits0+=each0&response0
            hits1+=each1&~response1
            twin=np.where(tick,np.where(twin,response1,response0),twin)
            at=np.where(tick,fresh,at)
            fresh+=tick*rng.geometric(.1,common)
            state=new
        visits+=state*(end-at)
        at[:]=end
        # Always-fresh alternative uses one draw for every date.
        for j in range(previous,end,1024):
            r=q.random((min(end-j,1024),)+common)
            independent[0]+=np.sum(r<low,0)
            independent[1]+=np.sum(r>=high,0)
        previous=end
        lo,hi,nu,_,_=limits(enter,leave,end-visits,visits)
        passive=cap(lo.max(1,keepdims=True),hi[b],nu[b])
        schemes={"passive":(passive,(visits+enter-leave)[b]/end)}
        for key,args in (("path",(enter,leave,starts-on,on)),("twins",(hits0,hits1,extra0,extra1))):
            stay,exit,z0,z1=(x[b] for x in args)
            _,up,var,_,_=limits(stay,exit,z0,z1)
            a=div(stay,z0)
            c=div(exit,z1)
            schemes[key]=(cap(np.ones_like(up),up,var),div(a,a+c))
        for label,ci in (("paired",intervals),("binomial",exact)):
            schemes[label]=counter((yes[b],no[b]),starts[b],ci)
        schemes["fresh"]=counter((independent[0][b],independent[1][b]),np.full_like(on[b],end),intervals)
        for label,(bound,estimate) in schemes.items():
            buy=bound>FEE
            comp=s[b]
            net=buy*(gross(M*estimate,v[b])-old[b]-FEE)
            def pop(x):return x.mean((1,2))
            yield end,label,dict(approve=pop(buy),wrong=pop(buy&(comp<=FEE)),
                  net=pop(net),hurt=pop(net< -1.e-10),bad_limit=pop(bound>comp+1.e-9),
                  target=pop(comp>FEE),ceiling=pop(np.maximum(0,comp-FEE)))


def tests(data):
    primary=data["paired"]
    family=(("approve","approve","passive",.25,.10),
         ("net","net","passive",.0014,.0005),
         ("versus_path","approve","path",.06,.01),
         ("fresh","approve","fresh",.14,.04))
    for title,k,rival,pred,cut in family:
        z=(primary[k]-data[rival][k])*(-1 if title=="fresh" else 1)
        half=se(z)*t.ppf(1-.025/len(family),len(z)-1)
        yield dict(question=title,forecast=pred,minimum=cut,mean=z.mean(),lo=z.mean()-half,
             hi=z.mean()+half,positive=(z>1.e-10).sum(),passes=int(z.mean()-half>cut))


def report(work,out):
    table,main,units=[],{},[]
    for n,label,x in generate(work):
        table.append(dict(n=n,design=label,**{k:v.mean() for k,v in x.items()}))
        if n==4096:
            main[label]=x
            units.extend(dict(seed=FIRST+i,design=label,**{k:v[i] for k,v in x.items()})
                         for i in range(N))
    save(out/"probe_table.csv",table)
    save(out/"probe_tests.csv",tests(main))
    save(out/"probe_units.csv",units)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
