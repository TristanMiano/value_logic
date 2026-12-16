"""Capacity, competence, ties and information in the dispatch experiment."""
import sys
from pathlib import Path
import numpy as np
from dispatcher import (file,fit,save,WIDTHS,SEEDS,Pairs,TIMES,U,X,A,B,ALL)
from dispatch_limit import pmf

F=A+B  # 2 on mixed pairs
RIGHT=np.c_[X,F-1]
WRONG=np.c_[X, -X[:,::2]*np.roll(X[:,1::2],1,axis=1)]
COUNT=np.c_[X,(F-1).mean(1)]
VARIANTS={"correct":(0,1200,RIGHT),"wrong":(0,1200,WRONG),
    "count":(0,1200,COUNT),"narrow":(4,6171,X),"wide":(64,100,X)}


def location(work,seed):
    return work/"dispatch"/f"scope_{seed}.npz"


def more(work,seed):
    p=location(work,seed)
    if p.exists():return
    data={}
    for name,(w,t,x) in VARIANTS.items():
        ts=(t,1200) if name=="narrow" else (t,)
        a=fit(seed,w,sorted(ts),x)
        if name=="narrow":
            np.testing.assert_array_equal(a[0],np.load(file(work,seed,w))[-1])
        data[name]=a[-1]
    np.savez(p,**data)


def measures(scores,cal,test,rule="free"):
    s=test.report(scores)
    a,b=test.d[:,:2].T/16
    a0=a==0
    if rule=="help":s=np.where(a0,-np.sign(b),s)
    if rule=="hurt":s=np.where(a0,np.sign(b),s)
    v=(s*a).mean()
    j=(-s*b).mean()
    tie=-(s*b*a0).mean()
    typ=(-s*(b+a/3)*~a0).mean()
    assert abs(j-v/3-tie-typ)<1.e-12
    gain,force,veto=test.predict(scores,cal.learn(scores))
    mix=((U[:,0]+U[:,1])/16-.5)
    c=(U[:,0]-U[:,1])/16
    x=scores-scores.mean()
    err=scores-U[:,0]/8
    return dict(mse=(err*err).mean(),c=(x@c)/(c@c),f=(x@mix)/(mix@mix),
            win=v,reverse=j,tie=tie,strict=typ,loss=np.abs(a).mean()-v,
            accuracy=((a*s>0).sum()/(a!=0).sum()),
            A=gain[0],local=gain[1],locked=gain[2])


def aggregate(groups):
    rows=[]
    for key,cells in groups.items():
        d=dict(zip(("model","step"),key))
        d["n"]=len(cells)
        for k in cells[0]:
            a=np.array([c[k] for c in cells])
            d[k]=a.mean()
            d[k+"_se"]=a.std(ddof=1)/np.sqrt(len(a))
        rows.append(d)
    return rows


def trajectory(work,out,extra):
    groups={}
    for seed in SEEDS:
        cal=Pairs(seed,2,4096)
        test=Pairs(seed,4000,65536)
        if extra:
            with np.load(location(work,seed)) as a:
                for key,(w,t,x) in VARIANTS.items():
                    groups.setdefault((key,t),[]).append(measures(a[key],cal,test))
        else:
            for w in WIDTHS:
                for t,s in zip(TIMES,np.load(file(work,seed,w))):
                    groups.setdefault((str(w),t),[]).append(measures(s,cal,test))
    save(out/("dispatch_budget.csv" if extra else "dispatch_trace.csv"),aggregate(groups))


def exact(out):
    rows=[]
    for n in (1,2,4,8,16,32,64):
        law=pmf(n)
        def m(g):return sum(g(a+b,-a+b)*w for (a,b),w in law.items())/(2*n)
        a=m(lambda a,b:abs(a))
        t=m(lambda a,b:abs(b)*(a==0))
        r=m(lambda a,b:2*n*(a==0))
        rows.append(dict(n=n,primary=a,chance=a/3,ties=r,impact=t,
                         minimum=a/3-t,maximum=a/3+t))
    save(out/"dispatch_ties.csv",rows)


if __name__=="__main__":
    cmd=sys.argv[1]
    work=Path(sys.argv[2])
    if cmd=="more":
        for seed in range(*map(int,sys.argv[3:5])):
            more(work,seed)
    elif cmd=="report":
        out=Path(sys.argv[3])
        exact(out)
        trajectory(work,out,False)
        trajectory(work,out,True)
    else:
        raise ValueError(cmd)
