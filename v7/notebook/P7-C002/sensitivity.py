"""Audit the local sign theorem with stationary finite differences and exact status masks."""
from pathlib import Path
import sys
import numpy as np
from succession import transition,stationary,group,loss,path,KEYS,MU,SLOTS
from succession_use import choices
from school import save


def compare(x,y,m,n,r,k):
    # Orient the pair by realized quality, recompute original coordinates separately below.
    mx,my = m[:,k-1],n[:,k-1]
    yes = (loss(r,x) < loss(r,y))[:,None]
    a = np.where(yes,x,y)
    d = np.where(yes,y,x)
    ai = np.where(yes,mx,my)
    di = np.where(yes,my,mx)
    B = loss(a,d)
    A,D = loss(r,a),loss(r,d)
    IA,ID = loss(r,ai)+.02*B,loss(r,di)+.02*B
    assert np.all(A<D)
    assert min(np.min(abs(v-w)/B) for v in (A,D) for w in (IA,ID))>1.e-10
    z = np.where((IA<D)[:,None],ai,d)
    hi = np.minimum(IA,D)
    advantage = (hi-A)/B
    t = np.clip(advantage,0.,1.)
    assert np.min(np.minimum(abs(advantage),abs(advantage-1)))>1e-10
    active = (advantage>0)&(advantage<1)
    direction = np.mean((r-a)*(a-z),1)/B
    q = np.arange(SLOTS+1)[None]/SLOTS
    prob = stationary(*transition(t[:,None],np.zeros((len(a),1))))
    h = (1-MU)*q/(MU/2+(1-MU)*t[:,None]*q)
    score = np.c_[np.zeros(len(a)),np.cumsum(h[:,:-1],1)]
    aa,dd = np.minimum(A,IA),np.minimum(D,ID)
    da,ad = np.minimum(A,ID),hi+t*(A-hi)+B*t*t/2
    local = (1-MU)*(aa[:,None]*q*q + (da+ad)[:,None]*q*(1-q) +
                    dd[:,None]*(1-q)*(1-q))+MU*.5*(A+D)[:,None]
    base = (prob*local).sum(1)
    covariance = (prob*score*(local-base[:,None])).sum(1)
    derivative = np.where(active,direction*covariance,0.)
    # Compare the general institutional code in the original orientation.
    # A first-order check had excessive truncation error on two steep curves.
    p,at_one = choices(x,y,mx,my,r,1.)
    np.testing.assert_allclose(base,at_one(p)["net_loss"],atol=1.e-14,rtol=1.e-10)
    e = 1.e-6
    a1,f1 = choices(x,y,mx,my,r,1-e)
    a2,f2 = choices(x,y,mx,my,r,1-2*e)
    full = at_one(p)["net_loss"]
    v1,v2 = f1(a1)["net_loss"],f2(a2)["net_loss"]
    fd = (3*full-4*v1+v2)/(2*e*B)
    err = np.abs(fd-derivative/B)
    assert np.max(err)<1.e-4, np.max(err)
    old,value = choices(x,y,mx,my,r,.75)
    delta = base-value(old)["net_loss"]
    current = value(old)["net_loss"]-at_one(old)["net_loss"]
    assert np.min(current)>-1e-12
    worse = delta>1e-12
    harmful = derivative>1.e-12
    helpful = derivative<-1.e-12
    return dict(rooms=len(x),fine_better=int(yes.sum()),active=int(active.sum()),
                negative_cov=int((active&(covariance<0)).sum()),harmful=int(harmful.sum()),
                helpful=int(helpful.sum()),zero=int((~active).sum()),
                instruct=int((active&(IA<D)).sum()),negative_adjust=int((active&(direction<0)).sum()),
                max_scaled_diff=float(err.max()),slope=np.mean(derivative/B),
                count_worse=int(worse.sum()),both_worse=int((worse&harmful).sum()),
                current_gain=current.mean(),current_se=current.std(ddof=1)/np.sqrt(len(x)),
                future_loss=delta.mean(),future_se=delta.std(ddof=1)/np.sqrt(len(x)),
                scaled_loss=np.mean(delta/B),loss_count=int((delta>.01*B).sum()))


def run(work,out):
    report = []
    for key in KEYS:
        with np.load(path(work,key,16)) as data:
            study = dict(data.items())
        for role in ("mid","quiet"):
            p = group(study,role)
            for k in (1,2,4,8):
                report.append(dict(site=key,role=role,k=k,**compare(*p,k)))
    save(out/"sensitivity.csv",report)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
