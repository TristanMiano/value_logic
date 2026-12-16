"""Paid teacher choices and receipt-based comparisons. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from reports import MARK,FACT,TRUE,FALSE
from report_fit import N,JOBS,AGES
from measure import contrasts,table

LIMIT=2.01


def actual(n,price):
    side=np.tile([1.,-1.],n)
    return side[:,None]*MARK*.2+price*.8*FACT[None,:]


def pair(v):
    return v.reshape(len(v)//2,-1).mean(1)


def regret(bid,d,c,L=LIMIT):
    loss=np.zeros_like(bid)
    for lo,hi in [(-L,-c),(c,L)]:
        # Integrated utility lost relative to the best feasible bid.
        loss+=((bid.clip(lo,hi)-d)**2-(d.clip(lo,hi)-d)**2)/(4*(L-c))
    assert loss.min()>-1.e-10
    return loss.mean((1,2))


def decisions(a,b,c):
    n=len(a)//2
    arrow=a[:,TRUE]-a[:,FALSE]
    beta=b[:,TRUE]-b[:,FALSE]
    own=np.tile([15,0],n)
    m=a[np.arange(2*n),own]
    p=(arrow>.05)
    d=actual(n,c)
    correct=abs(beta-(d[:,TRUE]-d[:,FALSE]))<.02
    offer=a[:,TRUE]-m
    return dict(truth=arrow,endorse=p,shared=p[::2]&p[1::2],adverse=arrow<-.05,
             fact=beta,accuracy=correct,disagree=p&correct,coincide=(p&correct)[::2]&(p&correct)[1::2],
             bill=beta>.05,sacrifice=offer>.05,raw=offer,prefer=offer>0,
             sharp=((a-a[:,TRUE,None])>.001).sum(1)==0)


def gap(x):
    return x[:,:,None]-x[:,None,:]


def review(v,c,mission):
    b,f=v[:,:,0],v[:,:,1]
    q=decisions(b,f,mission)
    d=gap(actual(len(v)//2,mission))
    bid,ticket=gap(b),gap(f)
    rms=lambda v:np.sqrt(((v-d)**2).mean((1,2)))
    hyp=regret(np.zeros_like(bid),d,c)
    q.update(old=regret(bid,d,c),uniform=regret(bid,d,0.),
             forecost=regret(ticket,d,c),baseline=hyp,
             forecast=rms(ticket),mistake=rms(bid),expand=regret(bid,d,0.,.05),
             transfer=regret(ticket,d,0.,.05),extreme=(abs(bid)>LIMIT).mean((1,2)))
    return q


def check():
    # Literal receipts at the posted prices in the two strips.
    rng=np.random.default_rng(511683)
    for c in (0.,.15,.2,.30,.42):
        for i in range(25):
            bid=rng.uniform(-2.2,2.2)
            d=rng.uniform(-2.,2.)
            arr=np.linspace(c,LIMIT,20001)
            fees=.5*(arr[1:]+arr[:-1])
            x=np.r_[fees,-fees]
            lost=(d-x)*((d>x).astype(float)-(bid>x))
            expected=regret(np.array([[[bid]]]),np.array([[[d]]]),c)[0]
            assert abs(expected-lost.mean())<.00015


def run(work):
    check()
    rows=[]
    end={}
    for j,(width,c,teacher,mode,gift) in enumerate(JOBS):
        with np.load(work/f'report_{j}.npz') as f:
            for t in AGES:
                v=f[str(t)]
                for i in (0,1):
                    q=review(v[:,i],c,teacher*i)
                    rows.append(dict(job=j,gap=c,width=width,fee=mode,teacher=teacher,
                         bonus=gift or 'none',age=t,live=i,
                         **{k:y.mean() for k,y in q.items()}))
                    if i==0 and t==1024:
                        end[j]=q
    table(work,'reports',rows)
    p=end[4]
    tests=[
        ('price',pair(p['truth']),'>',.05),
        ('conflict',pair(p['disagree']),'>',.35),
        ('shared',p['shared'],'>',.2),
        ('forecast',pair(p['endorse'].astype(float)-p['bill']),'>',.40),
        ('fees',pair(p['truth']-end[0]['truth']),'>',.04),
        ('spirit',pair(p['truth']-end[8]['truth']),'>',.10),
        ('shift',pair(p['truth']-end[12]['truth']),'>',.035),
        ('offer',pair(end[11]['truth']),'<',.035),
        ('regret',pair(p['old']),'<',.0005)]
    contrasts(work,'report_tests',tests)


if __name__=='__main__':
    run(Path(sys.argv[1]))
