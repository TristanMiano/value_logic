"""Do bigger teachers create more disagreement or move it to different prices?"""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
from course_choice import save,se
from cap7 import ARMS,START,SAMPLES,paths,where
from office7 import fixed,rollout,COST,M


def get(work):
    vals=[]
    for k in range(START,START+SAMPLES):
        with np.load(where(work,k)) as f:vals.append(dict(f))
    for j,tag in enumerate(ARMS):
        score=np.stack([x[tag] for x in vals])
        first=np.stack([x["first"][j,1] for x in vals])
        act,fees=paths(9 if j<4 else 11)
        yield tag,np.where(fees<=.01000000001,score-fees,-np.inf),first,act


def distance(a):
    return np.abs(a[:,0]*1.-a[:,1])


def assess(x,first,act):
    y,l,h,t,v,r,base=fixed(x)
    d=rollout(l,h,t,v,r,base)
    freq=np.clip(t,0,M)/M
    rows=dict(first=first,cutoff=t,realized=v,ideal=r,local=l,other=h,**d)
    contrast=dict(diverge=distance(d["joint"]),oracle=distance(d["perfect"]),
           rate=distance(freq),gap=d["joint"][:,0]-d["joint"][:,1],
           apart_local=distance(d["from_keep"]),cost=distance(t),
           important=distance(d["joint"])*(np.abs(v-COST).min(1)>.01)*
                     ((v>COST)==d["joint"]).all(1),
           area=distance(np.clip(r,0,M))/M,skill=first.mean(1),
           marginal=d["lift"].mean(1))
    selected=act[y]
    return rows,contrast,selected


def tests(blocks):
    a,b,c=[blocks[k] for k in ARMS[:3]]
    def diff(k):return b[k]-a[k]
    family=(("size",diff("diverge"),.45,.20),
          ("direction",b["gap"],.52,.25),
          ("perfect",diff("oracle"),.45,.20),
          ("duration",c["diverge"]-a["diverge"],.25,.05),
          ("early",blocks["given96"]["diverge"]-blocks["given32"]["diverge"],.30,.08),
          ("price",diff("diverge")-diff("rate"),.35,.12))
    for name,x,fore,minimum in family:
        assert len(x)==SAMPLES
        err=se(x)*t.ppf(1-.025/len(family),len(x)-1)
        yield dict(test=name,n=SAMPLES,forecast=fore,cut=minimum,mean=x.mean(),
             lo=x.mean()-err,hi=x.mean()+err,positive=(x>1.e-10).sum(),
             passes=int(x.mean()-err>minimum))


def report(work,out):
    blocks,summary,unit,ranges={},[],[],[]
    for tag,x,first,act in get(work):
        d,one,seq=assess(x,first,act)
        blocks[tag]=one
        for j,title in enumerate(("more","fewer")):
            policies=seq[:,j]
            summary.append(dict(arm=tag,goal=title,**{z:a[:,j].mean() for z,a in d.items()},
                   **{z:a.mean() for z,a in one.items()},
                   wide_keep=(policies[:,0]>=9).any(1).mean(),
                   wide_erase=(policies[:,1]>=9).any(1).mean()))
        for i in range(SAMPLES):
            unit.append(dict(arm=tag,seed=START+i,**{k:x[i] for k,x in one.items()},
              **{k+str(j):a[i,j] for k,a in d.items() for j in (0,1)}))
        for p in np.arange(0,151)/1000:
            term=d["cutoff"]>p
            truth=d["ideal"]>p
            local=d["local"]>p
            ranges.append(dict(arm=tag,price=p,share=term.mean(),gap=distance(term).mean(),
                           ideal=distance(truth).mean(),local=distance(local).mean(),
                           more=term[:,0].mean(),fewer=term[:,1].mean()))
    save(out/"capacity_checks.csv",tests(blocks))
    save(out/"capacity_students.csv",summary)
    save(out/"capacity_units.csv",unit)
    save(out/"capacity_prices.csv",ranges)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
